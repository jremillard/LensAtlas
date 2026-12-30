"""Zoom lens, 10 elements, 28.81 to 67.2 mm, f/3.87 to 7.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d20
    1: (20.1561, 18.429622),
    2: (7.6496, 29.620556),
    3: (1.92, 41.578493),
}


def rows(d6, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (66.214, 1.408, 1.79668),  # 1
        (18.0261, 3.456, None),
        (44.7314, 1.28, 1.79668),
        (22.9482, 2.304, None),
        (21.1664, 3.84, 1.7552),  # 5
        (50.1451, d6, None),
        (20.3433, 2.56, 1.62041),
        (-331.3322, 1.92, None),
        (17.0517, 3.444, 1.56883),
        (-20.4, 1.024, 1.86074),  # 10
        (-199.8006, 0.64, None),
        (-41.9971, 2.822, 1.81554),
        (18.4345, 0.64, None),
        (28.207, 2.594, 1.65128),
        (-19.3152, 0.64, None),  # 15
        (INF, 4.48, None),
        (-18.3092, 2.304, 1.7552),
        (-15.2373, 4.48, None),
        (-10.0186, 1.536, 1.79668),
        (-26.791, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5737129A/embodiment-2")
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
