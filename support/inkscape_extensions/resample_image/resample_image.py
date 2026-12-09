#!/usr/bin/env python3
"""Resample selected raster images to a given DPI.

Equivalent to Export PNG -> Selection at the given DPI, then putting the
result back at the same position and size as the original image.
"""
import base64
import os
import tempfile

import inkex
from inkex.command import inkscape


def parent_transform(el):
    p = el.getparent()
    if p is not None and hasattr(p, "composed_transform"):
        return p.composed_transform()
    return inkex.Transform()


class ResampleImageDpi(inkex.EffectExtension):
    def add_arguments(self, pars):
        pars.add_argument("--dpi", type=float, default=1200.0)
        pars.add_argument("--only_selected", type=inkex.Boolean, default=True)

    def effect(self):
        images = [e for e in self.svg.selection if isinstance(e, inkex.Image)]
        if not images:
            raise inkex.AbortExtension("Select at least one raster image.")

        # Make sure every image has an id before exporting the document.
        ids = [img.get_id() for img in images]

        # 1 CSS px expressed in user units (handles viewBox scaling).
        px = self.svg.unittouu("1px")
        vb = self.svg.get_viewbox()
        vb_x, vb_y = vb[0], vb[1]

        with tempfile.TemporaryDirectory() as tmp:
            svg_path = os.path.join(tmp, "doc.svg")
            self.document.write(svg_path)

            out = inkscape(svg_path, "--query-all")
            if isinstance(out, bytes):
                out = out.decode("utf-8", "replace")
            boxes = {}
            for line in out.splitlines():
                p = line.split(",")
                if len(p) == 5:
                    try:
                        boxes[p[0]] = tuple(float(v) for v in p[1:])
                    except ValueError:
                        pass

            for img, oid in zip(images, ids):
                if oid not in boxes:
                    inkex.errormsg(f"Could not get bounding box of {oid}, skipped.")
                    continue
                qx, qy, qw, qh = boxes[oid]

                png = os.path.join(tmp, f"{oid}.png")
                args = [
                    f"--export-id={oid}",
                    "--export-type=png",
                    f"--export-filename={png}",
                    f"--export-dpi={self.options.dpi}",
                    "--export-background-opacity=0",
                ]
                if self.options.only_selected:
                    args.append("--export-id-only")
                inkscape(svg_path, *args)

                with open(png, "rb") as f:
                    data = base64.b64encode(f.read()).decode("ascii")

                new = inkex.Image()
                new.set("xlink:href", "data:image/png;base64," + data)
                new.set("x", f"{vb_x + qx * px:.6f}")
                new.set("y", f"{vb_y + qy * px:.6f}")
                new.set("width", f"{qw * px:.6f}")
                new.set("height", f"{qh * px:.6f}")
                new.set("preserveAspectRatio", "none")
                # Bounding box is in document coordinates; undo the parent's transform.
                new.transform = -parent_transform(img)

                label = img.get("inkscape:label")
                if label:
                    new.set("inkscape:label", label)

                parent = img.getparent()
                parent.insert(parent.index(img), new)
                parent.remove(img)
                new.set("id", oid)


if __name__ == "__main__":
    ResampleImageDpi().run()
