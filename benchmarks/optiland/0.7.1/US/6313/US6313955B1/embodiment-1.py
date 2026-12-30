"""Camera lens, 7 elements, 147 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d7, d15
    1: (INF, 28.65, 77.020589),
    2: (5894.5, 23.46, 82.200589),
    3: (1035.6, 1.2, 104.460589),
}


def rows(d7, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (58.699, 9.24, 1.72916),  # 1
        (347.419, 0.2, None),
        (49.145, 6.31, 1.618),
        (75.376, 6.16, None),
        (212.17, 3.0, 1.6668),  # 5
        (34.71, 8.02, None),
        (INF, d7, None),
        (62.065, 3.93, 1.804),
        (283.42, 1.23, None),
        (-159.424, 2.5, 1.64769),  # 10
        (62.995, 4.18, None),
        (-59.068, 3.18, 1.84666),
        (-72.798, 6.13, None),
        (444.298, 5.09, 1.834),
        (-86.179, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6313955B1/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
