"""US9645367B2/table-1: zoom lens, 18 elements, 153.5 to 440 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d6, d9, d17, d26, d33; F/4 is assumed, no result depends on it
    1: (153.5, 4.0, 19.995, 50.87, 26.239, 29.522, 50.736749),
    2: (260.0, 4.0, 82.586, 27.22, 21.425, 18.749, 66.323978),
    3: (440.0, 4.0, 133.054, 3.5, 8.433, 1.9, 96.165225),
}


def rows(d6, d9, d17, d26, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (316.957, 2.966, (1.7495, 35.3)),  # 1
        (135.722, 0.45, None),
        (145.847, 8.089, (1.497, 81.6)),
        (1973.988, 0.1, None),
        (159.562, 8.683, (1.53775, 74.7)),  # 5
        (-1106.779, d6, None),
        (93.601, 4.547, (1.71736, 29.5)),
        (-594.28, 1.6, (1.7859, 44.2)),
        (57.359, d9, None),
        (79.178, 6.05, (1.51633, 64.1)),  # 10
        (-3090.887, 1.775, None),
        (-86.7, 1.45, (1.8061, 40.9)),
        (261.975, 1.75, None),
        (51.537, 7.015, (1.6398, 34.5)),
        (-92.009, 1.563, (1.757, 47.8)),  # 15
        (84.591, 4.7, None),
        (INF, d17, None),  # 17: stop
        (303.474, 1.703, (1.71736, 29.5)),
        (88.857, 0.7, None),
        (136.264, 6.071, (1.618, 63.4)),  # 20
        (-78.404, 0.885, None),
        (504.407, 7.164, (1.58913, 61.2)),
        (-38.141, 1.4, (1.7495, 35.3)),
        (-304.892, 0.1, None),
        (85.399, 6.254, (1.65844, 50.9)),  # 25
        (-209.169, d26, None),
        (195.066, 1.3, (1.83481, 42.7)),
        (54.584, 2.158, None),
        (1009.436, 4.614, (1.71736, 29.5)),
        (-45.585, 1.684, (1.497, 81.6)),  # 30
        (-122.906, 14.518, None),
        (-52.996, 1.3, (1.804, 46.6)),
        (445.364, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9645367B2/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
