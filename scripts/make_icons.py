import os
import xml.etree.ElementTree as ET


def rrect(x: float, y: float, w: float, h: float, r: float) -> str:
    """Return a solid rounded-rectangle SVG path string."""
    r = min(r, w / 2, h / 2)
    return (
        f"M {x + r:g} {y:g} "
        f"H {x + w - r:g} Q {x + w:g} {y:g} {x + w:g} {y + r:g} "
        f"V {y + h - r:g} Q {x + w:g} {y + h:g} {x + w - r:g} {y + h:g} "
        f"H {x + r:g} Q {x:g} {y + h:g} {x:g} {y + h - r:g} "
        f"V {y + r:g} Q {x:g} {y:g} {x + r:g} {y:g} Z"
    )


def get_icon_paths(name: str, main_color: str, accent_color: str) -> list[tuple[str, str, str]]:
    """Return list of (d, fill, fill_rule) tuples for each solid glyph."""
    if name == "home":
        # Solid modern pitched-roof house with bold rounded doorway
        house = (
            "M 24 7 L 42 21.5 Q 43 22.3 42.3 23.3 Q 41.7 24 40.7 24 "
            "H 38 V 39 Q 38 42 35 42 H 13 Q 10 42 10 39 V 24 "
            "H 7.3 Q 6.3 24 5.7 23.3 Q 5 22.3 6 21.5 Z"
        )
        doorway = rrect(20, 28, 8, 14, 2)
        return [
            (house, main_color, "nonzero"),
            (doorway, accent_color, "nonzero"),
        ]
    if name == "overview":
        # Asymmetric editorial bento grid with top-right accent tile
        return [
            (rrect(6, 6, 17, 21, 3), main_color, "nonzero"),
            (rrect(6, 30, 17, 12, 3), main_color, "nonzero"),
            (rrect(26, 21, 16, 21, 3), main_color, "nonzero"),
            (rrect(26, 6, 16, 12, 3), accent_color, "nonzero"),
        ]
    if name == "concentration":
        # Ascending wealth-to-GDP bars with tall extreme-tier outlier bar
        return [
            (rrect(6, 28, 7, 14, 2), main_color, "nonzero"),
            (rrect(16, 21, 7, 21, 2), main_color, "nonzero"),
            (rrect(26, 14, 7, 28, 2), main_color, "nonzero"),
            (rrect(36, 6, 7, 36, 2), accent_color, "nonzero"),
        ]
    if name == "billionaires":
        # Bold executive bust silhouette with side rank diamond
        head = (
            "M 20 8 C 23.87 8 27 11.13 27 15 C 27 18.87 23.87 22 20 22 "
            "C 16.13 22 13 18.87 13 15 C 13 11.13 16.13 8 20 8 Z"
        )
        torso = (
            "M 8 37 C 8 29.8 13.4 25 20 25 C 26.6 25 32 29.8 32 37 "
            "V 39 C 32 40.66 30.66 42 29 42 H 11 C 9.34 42 8 40.66 8 39 Z"
        )
        diamond = "M 37 9 L 43 16 L 37 23 L 31 16 Z"
        return [
            (head, main_color, "nonzero"),
            (torso, main_color, "nonzero"),
            (diamond, accent_color, "nonzero"),
        ]
    if name == "methodology":
        # Solid ledger sheet with transparent cutout rules + editorial bookmark bar
        sheet = (
            f"{rrect(8, 6, 25, 36, 4)} "
            f"{rrect(13, 14, 15, 3.5, 1.5)} "
            f"{rrect(13, 21, 15, 3.5, 1.5)} "
            f"{rrect(13, 28, 10, 3.5, 1.5)}"
        )
        bookmark = rrect(36, 6, 4.5, 36, 2.25)
        return [
            (sheet, main_color, "evenodd"),
            (bookmark, accent_color, "nonzero"),
        ]
    if name == "reset":
        # Solid C-arc loop with bold geometric arrowhead
        arc = (
            "M 38.74 13.67 A 18 18 0 1 0 38.74 34.33 "
            "L 33.42 30.60 A 11.5 11.5 0 1 1 33.42 17.40 Z"
        )
        arrow = "M 42 7 V 20 H 29 Z"
        return [
            (arc, main_color, "nonzero"),
            (arrow, accent_color, "nonzero"),
        ]
    if name == "filter":
        # Solid two-piece geometric funnel
        hopper = "M 6 9 Q 6 7 8 7 H 40 Q 42 7 42 9 L 30 23 H 18 Z"
        stem = "M 19 26 H 29 V 37 L 21 41 Z"
        return [
            (hopper, main_color, "nonzero"),
            (stem, accent_color, "nonzero"),
        ]
    raise ValueError(f"Unknown icon name: {name}")


def build_svg(name: str, variant: str) -> str:
    main_color = "#D9D9D9" if variant == "default" else "#FFFFFF"
    accent_color = "#D9D9D9" if variant == "default" else "#DC0000"
    paths = get_icon_paths(name, main_color, accent_color)
    path_lines = []
    for d, fill, rule in paths:
        rule_attr = f' fill-rule="{rule}"' if rule != "nonzero" else ""
        path_lines.append(f'  <path d="{d}" fill="{fill}"{rule_attr}/>')
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" '
        'width="48" height="48">\n'
        + "\n".join(path_lines)
        + "\n</svg>\n"
    )


def validate_svg(filepath: str, content: str) -> None:
    if "stroke" in content.lower():
        raise ValueError(f"Validation failed for {filepath}: contains 'stroke'.")
    try:
        root = ET.fromstring(content)
    except ET.ParseError as exc:
        raise ValueError(f"Validation failed for {filepath}: invalid XML ({exc}).") from exc

    if root.attrib.get("viewBox") != "0 0 48 48":
        raise ValueError(f"Validation failed for {filepath}: viewBox must be '0 0 48 48'.")

    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if tag not in ("svg", "path"):
            raise ValueError(f"Validation failed for {filepath}: forbidden element <{tag}>.")
        for attr in elem.attrib:
            if "stroke" in attr.lower():
                raise ValueError(f"Validation failed for {filepath}: forbidden attribute '{attr}'.")
        d = elem.attrib.get("d", "").strip()
        if d.startswith(("M 0 0", "M0 0")):
            raise ValueError(f"Validation failed for {filepath}: potential background path.")


def main() -> None:
    out_dir = "icons"
    os.makedirs(out_dir, exist_ok=True)
    names = ["home", "overview", "concentration", "billionaires", "methodology", "reset", "filter"]
    variants = ["default", "active"]

    created = []
    for name in names:
        for variant in variants:
            filepath = os.path.join(out_dir, f"{name}_{variant}.svg")
            svg_text = build_svg(name, variant)
            validate_svg(filepath, svg_text)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(svg_text)
            created.append(filepath)

    if len(created) != 14:
        raise RuntimeError(f"Expected 14 SVG files, created {len(created)}.")

    print(f"Created and validated {len(created)} SVG icons:")
    for path in created:
        print(f"  - {path}")


if __name__ == "__main__":
    main()