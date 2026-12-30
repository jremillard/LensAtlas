"""Camera lens, 6 elements, 10.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 3.64583

ASPHERES = {  # surface: K, A4, A6
    1: (8.00699, -0.00147327, 7.30169e-05),
    2: (-36.5224, -0.000544314, 5.29084e-05),
    3: (-3.2783, 0.000982143, 1.93818e-05),
    4: (-1.26439, 0.00125692, -7.42342e-06),
    6: (-5.37243, 0.0010093, 8.59265e-05),
    7: (-90.0, 0.00244487, 0.000102366),
    8: (-5.01056, 0.00862296, 6.49491e-05),
    9: (0.61497, 0.00264291, 0.000435217),
    10: (0.718277, 0.00335315, -0.000154486),
    11: (1.51189, 0.00561145, -0.000170734),
    12: (0.904194, -0.00662979, -0.00015575),
    13: (-0.00657254, -0.00921593, 2.82444e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-15.0, 1.3, 1.72916),  # 1
    (17.96, 1.95, None),
    (6.796, 1.4, 1.5924),
    (-7.146, 0.97, None),
    (INF, 0.2, None),  # 5
    (-14.236, 0.8, 1.80518),
    (-98.169, 0.2, None),
    (5.334, 1.2, 1.64),
    (4.199, 1.35, None),
    (5.372, 1.8, 1.5924),  # 10
    (9.899, 1.28, None),
    (5.128, 1.0, 1.84666),
    (3.875, 4.547645, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9918003B2/example-2-tele-middle")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=20.26)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
