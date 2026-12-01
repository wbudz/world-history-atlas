#!/usr/bin/env python
"""Remove unnecessary groups (Inkscape 1.2+).

A group is unnecessary when ALL of these hold:
  1. it contains exactly one child element,
  2. its name is auto-generated: "g" followed only by digits,
  3. it is not a top-level group (its parent is not the root <svg>),
  4. it is not a layer.

Such groups are ungrouped repeatedly until none remain.
The group's transform, opacity and inherited properties (given either as
attributes like fill="..." or in style="...") are pushed down to the child so the drawing looks exactly the same afterwards.
Groups that cannot be removed safely (clip-path, mask, filter, blend mode,
unknown/namespaced attributes, groups inside <defs>/<clipPath>/etc.) are
left alone.
"""
import re

import inkex

AUTO_NAME = re.compile(r"^g\d+$")

# Style properties that do not simply "inherit" into a child.
UNSAFE_STYLE = {"clip-path", "mask", "filter", "mix-blend-mode", "isolation"}

# Plain XML attributes a group may carry besides presentation attributes.
PLAIN_ATTRS = {"id", "style", "transform"}

# Presentation attributes (fill="...", stroke-width="...", font-size="..." ...)
# that can be pushed down to the single child. Properties that are NOT
# inherited (opacity, display) are handled separately in ungroup().
PRESENTATION = {
    "alignment-baseline", "baseline-shift", "clip-rule", "color",
    "color-interpolation", "color-interpolation-filters", "color-rendering",
    "cursor", "direction", "display", "dominant-baseline", "fill",
    "fill-opacity", "fill-rule", "font", "font-family", "font-size",
    "font-size-adjust", "font-stretch", "font-style", "font-variant",
    "font-weight", "glyph-orientation-horizontal",
    "glyph-orientation-vertical", "image-rendering", "kerning",
    "letter-spacing", "marker-end", "marker-mid", "marker-start",
    "opacity", "paint-order", "pointer-events", "shape-rendering",
    "stroke", "stroke-dasharray", "stroke-dashoffset", "stroke-linecap",
    "stroke-linejoin", "stroke-miterlimit", "stroke-opacity", "stroke-width",
    "text-anchor", "text-decoration", "text-rendering", "unicode-bidi",
    "visibility", "word-spacing", "writing-mode",
}

CANDIDATES = (
    "//svg:g[not(ancestor::svg:defs or ancestor::svg:clipPath or "
    "ancestor::svg:mask or ancestor::svg:pattern or ancestor::svg:marker or "
    "ancestor::svg:symbol)]"
)


def element_children(node):
    """Child elements only (skips comments / processing instructions)."""
    return [c for c in node if isinstance(c.tag, str)]


class RemoveUnnecessaryGroups(inkex.EffectExtension):
    def add_arguments(self, pars):
        pars.add_argument("--selection_only", type=inkex.Boolean, default=False)

    # ------------------------------------------------------------------ #
    def is_unnecessary(self, group):
        parent = group.getparent()
        # 3) not top-level (parent missing = already removed; parent is
        #    the root = top-level)
        if parent is None or parent.getparent() is None:
            return False
        # 4) not a layer
        if group.get("inkscape:groupmode") == "layer":
            return False
        # 2) auto-generated name: custom label wins, otherwise the id
        name = group.get("inkscape:label") or group.get("id") or ""
        if not AUTO_NAME.match(name):
            return False
        # 1) exactly one child element
        children = element_children(group)
        if len(children) != 1 or not isinstance(children[0], inkex.ShapeElement):
            return False
        # Safety: anything we can't push down to the child -> keep the group
        for key in group.attrib:
            if ":" in key or "}" in key:  # namespaced (lock flag, label, ...)
                return False
            if key not in PLAIN_ATTRS and key not in PRESENTATION:
                return False
        props = self.group_properties(group)
        if any(k in props for k in UNSAFE_STYLE):
            return False
        try:
            float(props.get("opacity", 1))
            float(self.child_value(children[0], "opacity") or 1)
        except ValueError:
            return False
        return True

    # ------------------------------------------------------------------ #
    @staticmethod
    def group_properties(group):
        """Effective properties of the group: attributes, overridden by style."""
        props = {k: v for k, v in group.attrib.items() if k in PRESENTATION}
        props.update(group.style.items())
        return props

    @staticmethod
    def child_value(child, name):
        """The child's own value for a property (style beats attribute)."""
        if name in child.style:
            return child.style[name]
        return child.attrib.get(name)

    # ------------------------------------------------------------------ #
    def ungroup(self, group):
        parent = group.getparent()
        child = element_children(group)[0]

        # Transform: group's transform applies after the child's own.
        child.transform = group.transform @ child.transform

        # Properties: opacity multiplies, everything else is copied unless
        # the child already sets it itself (as attribute or in its style).
        props = self.group_properties(group)
        for key, value in props.items():
            if key == "opacity":
                continue
            if self.child_value(child, key) is None:
                child.attrib[key] = value
        if "opacity" in props:
            opacity = float(props["opacity"]) * float(
                self.child_value(child, "opacity") or 1
            )
            child.style.pop("opacity", None)
            child.attrib.pop("opacity", None)
            if opacity != 1:
                child.style["opacity"] = "{:g}".format(opacity)

        # Put the child exactly where the group was, then drop the group.
        parent.insert(parent.index(group), child)
        parent.remove(group)

    # ------------------------------------------------------------------ #
    def effect(self):
        scope = None
        if self.options.selection_only:
            if not self.svg.selection:
                inkex.errormsg("Nothing selected.")
                return
            scope = set()
            for elem in self.svg.selection:
                scope.update(elem.iter())

        removed = 0
        changed = True
        while changed:
            changed = False
            for group in self.svg.xpath(CANDIDATES):
                if scope is not None and group not in scope:
                    continue
                if self.is_unnecessary(group):
                    self.ungroup(group)
                    removed += 1
                    changed = True

        inkex.errormsg("Removed {} unnecessary group(s).".format(removed))


if __name__ == "__main__":
    RemoveUnnecessaryGroups().run()
