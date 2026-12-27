"""US11480776B2/example-3: zoom lens, 11 elements, 8.1 to 14.9 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d8, d16, d22
    1: (8.1, 4.1, 25.51, 4.8, 13.32),
    2: (11.12, 4.1, 12.33, 4.85, 17.61),
    3: (14.9, 4.1, 3.31, 4.77, 23.08),
}


def rows(d8, d16, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (83.873, 2.5, (1.76385, 48.5)),  # 1
        (14.974, 13.68, None),
        (-230.641, 1.35, (1.53775, 74.7)),
        (22.011, 4.85, None),
        (-68.215, 1.2, (1.883, 40.8)),  # 5
        (67.659, 0.24, None),
        (32.48, 4.86, (1.7888, 28.4)),
        (-72.841, d8, None),
        (INF, 1.0, None),
        (18.484, 1.0, (1.95375, 32.3)),  # 10
        (10.327, 4.7, (1.61772, 49.8)),
        (-156.686, 2.5, None),
        (INF, 6.15, None),  # 13: stop
        (194.627, 0.9, (1.673, 38.1)),
        (11.192, 4.23, (1.76385, 48.5)),  # 15
        (-209.302, d16, None),
        (49.01, 4.2, (1.43875, 94.7)),
        (-31.263, 0.8, None),
        (306.566, 3.91, (1.43875, 94.7)),
        (-26.719, 2.06, None),  # 20
        (-14.575, 1.4, (2.001, 29.1)),
        (-30.176, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11480776B2/example-3")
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
