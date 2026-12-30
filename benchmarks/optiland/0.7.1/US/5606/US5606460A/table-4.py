"""Zoom lens, 10 elements, 38.8 to 110.5 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.0894, 4.0239, 2.7541, 15.3352, 9.600599),
    2: (11.6587, 2.2658, 4.5123, 5.74, 31.998795),
    3: (16.2726, 1.5123, 5.2657, 1.1521, 52.07459),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (45.0525, 3.893, 1.5186),  # 1
        (-38.2984, 1.381, 1.86074),
        (-67.7399, d3, None),
        (-21.1121, 1.256, 1.7481),
        (18.7929, 0.879, None),  # 5
        (18.5014, 1.884, 1.86074),
        (57.8271, d7, None),
        (107.9504, 1.758, 1.5186),
        (-25.8609, d9, None),
        (INF, 1.884, None),  # 10
        (40.0922, 3.265, 1.5186),
        (-10.724, 1.507, 1.80518),
        (-19.5245, d13, None),
        (-149.4337, 2.888, 1.80518),
        (-26.0698, 1.633, None),  # 15
        (-32.987, 1.381, 1.84042),
        (-169.9714, 3.767, None),
        (-16.6274, 1.507, 1.77279),
        (-294.9844, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5606460A/table-4")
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
