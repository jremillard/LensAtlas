"""Lens with several focus positions, 8 elements, 124.12 to 123.76 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d15, d17
    1: (15.05, 29.1, 3.02, 58.974609),
    2: (15.05, 9.75, 5.79, 75.519665),
    3: (6.42, 29.1, 3.02, 58.984656),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (103.993, 7.61, 1.5924),  # 1
        (-210.005, 5.49, None),
        (63.688, 6.0, 1.5924),
        (100.064, 4.72, None),
        (-79.098, 2.68, 1.62973),  # 5
        (95.308, d6, None),
        (INF, 1.48, None),
        (-2042.561, 1.5, 1.57024),
        (79.641, 5.13, None),
        (-63.539, 3.5, 1.7725),  # 10
        (-51.847, 0.1, None),
        (77.423, 6.23, 1.5924),
        (-79.423, d13, None),
        (-152.006, 4.72, 1.7725),
        (-46.354, d15, None),  # 15
        (-39.317, 1.7, 1.61641),
        (1037.828, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-17")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
