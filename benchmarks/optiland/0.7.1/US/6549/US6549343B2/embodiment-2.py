"""Camera lens, 8 elements, 94 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (INF, 1.2),
    2: (4780.55, 3.56),
    3: (562.496, 24.25),
}


def rows(d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (65.347, 6.76, 1.83481),  # 1
        (301.499, 0.2, None),
        (36.828, 11.91, 1.43875),
        (255.834, 2.83, None),
        (437.454, 11.0, 1.71736),  # 5
        (23.753, 8.71, None),
        (INF, 4.46, None),
        (-39.942, 2.2, 1.61293),
        (39.942, 6.87, 1.7859),
        (-73.084, 6.62, None),  # 10
        (150.411, 4.46, 1.834),
        (-150.411, d12, None),
        (43.746, 2.4, 1.62004),
        (37.508, 2.96, None),
        (99.977, 3.41, 1.51633),  # 15
        (577.098, 39.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549343B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
