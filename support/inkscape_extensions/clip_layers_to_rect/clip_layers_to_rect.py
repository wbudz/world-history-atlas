#!/usr/bin/env python3
"""Clip every group in a layer to a single rectangle at the layer's first or last position.

For each layer (inkscape:groupmode="layer"):
  1. The clip item = the first or last child of the layer that is either
       - a bare <rect> placed directly in the layer, or
       - a <g> containing exactly one element which is a <rect>.
  2. The clip item is moved to the top of the layer (last in document order).
  3. Every other child object of the layer (groups, paths, text, ...,
     grouped or not) is clipped to the rectangle, like Object > Clip >
     Set Clip, and the clip item is consumed.

Tested against the Inkscape 1.2+ inkex API.
"""
import inkex
from inkex import ClipPath, Group, Rectangle


def is_layer(el):
    return el.get("inkscape:groupmode") == "layer"


class ClipLayersToRect(inkex.EffectExtension):
    def add_arguments(self, pars):
        pars.add_argument(
            "--wrap",
            type=inkex.Boolean,
            default=False,
            help="Wrap all objects in one group and clip that, instead of "
            "clipping each object separately",
        )

    # ------------------------------------------------------------------ helpers
    @staticmethod
    def candidate_items(layer):
        """All drawable children (not sub-layers) in document order."""
        return [
            c
            for c in layer
            if isinstance(c, inkex.ShapeElement) and not is_layer(c)
        ]

    @staticmethod
    def clip_rect_of(item):
        """Return (rect, transform-in-layer-coordinates) if `item` is a valid clip
        item, else None.  `item` is either a bare rect or a group holding exactly
        one element which is a rect."""
        if isinstance(item, Rectangle):
            return item, item.transform
        if isinstance(item, Group):
            kids = [c for c in item if isinstance(c, inkex.BaseElement)]
            if len(kids) == 1 and isinstance(kids[0], Rectangle):
                return kids[0], item.transform @ kids[0].transform
        return None

    def make_clip(self, rect, tf):
        """Create a <clipPath> in defs containing a copy of `rect` with transform `tf`."""
        clip = ClipPath()
        clip.set("clipPathUnits", "userSpaceOnUse")
        self.svg.defs.append(clip)
        clip.get_id()  # assigns a unique id

        r = rect.copy()
        if "id" in r.attrib:
            del r.attrib["id"]
        r.transform = tf
        clip.append(r)
        r.get_id()
        return clip

    def apply_clip(self, target, rect, rect_tf):
        # The clipPath is interpreted in the *target's* local coordinate system
        # (i.e. after the target's own transform), so express the rectangle's
        # position, given in layer coordinates, relative to the target.
        tf = (-target.transform) @ rect_tf
        clip = self.make_clip(rect, tf)
        target.set("clip-path", f"url(#{clip.get_id()})")

    # ------------------------------------------------------------------- effect
    def effect(self):
        layers = self.svg.xpath('//svg:g[@inkscape:groupmode="layer"]')
        done = 0

        for layer in layers:
            items = self.candidate_items(layer)
            if len(items) < 2:
                continue

            # The clip item may sit at either end of the layer: Inkscape's
            # Objects panel lists the topmost object first, so the "last" item
            # there is the FIRST one in the XML (bottom of the z-order).
            clip_item = None
            found = None
            for candidate in (items[0], items[-1]):
                found = self.clip_rect_of(candidate)
                if found is not None:
                    clip_item = candidate
                    break
            if clip_item is None:
                continue  # not a layer of the expected shape
            rect, rect_tf = found

            # Every other drawable child is clipped, grouped or not
            targets = [g for g in items if g is not clip_item]

            # Step 2: make sure the clip item is the topmost one
            layer.remove(clip_item)
            layer.append(clip_item)

            if self.options.wrap:
                wrapper = Group()
                wrapper.set("inkscape:label", "clipped")
                layer.insert(layer.index(targets[0]), wrapper)
                for t in targets:
                    wrapper.append(t)  # re-parents, keeps z-order
                targets = [wrapper]

            # Step 3: clip
            for t in targets:
                if t.get("clip-path"):
                    # already clipped: nest it so the old clip is preserved
                    wrapper = Group()
                    layer.insert(layer.index(t), wrapper)
                    wrapper.append(t)
                    t = wrapper
                self.apply_clip(t, rect, rect_tf)

            # "Set Clip" consumes the clipping object
            layer.remove(clip_item)
            done += 1

        if done == 0:
            inkex.errormsg(
                "No suitable layers found. A layer needs at least one object plus "
                "a clip item (a rectangle, or a group containing exactly one "
                "rectangle) as its first or last child."
            )


if __name__ == "__main__":
    ClipLayersToRect().run()
