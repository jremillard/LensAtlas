"""Camera lens, 7 elements, 11.27 mm, f/3.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.57  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.15, 1.45),  # 1
    (-10.43, 1.86, None),
    (-4.45, 0.77, 1.8),
    (11.72, 5.65, 1.49),
    (-8.01, 0.19, None),  # 5
    (-18.371, 4.62, 1.62),
    (-14.531, 0.19, None),
    (57.371, 6.92, 1.62),
    (-18.7, 0.19, None),
    (36.623, 1.54, 1.72),  # 10
    (10.11, 11.0, 1.62),
    (-57.652, 14.56, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4525039A/table-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
