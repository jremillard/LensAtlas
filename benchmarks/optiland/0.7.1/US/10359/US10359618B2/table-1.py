"""Objective for a stereo laparoscope, visible and near infrared, 10 elements, 1.44 mm, f/2.219. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.072  # no value depends on it
DISTANCE = 49.8949  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0311053, -0.0194017, 0.0013548),
    3: (0.0, -0.00635979, 0.002552, 0.00770975),
    12: (0.0, 0.000152703, -6.39236e-05, 0.000426605),
    15: (0.0, 0.0324254, 0.0044179, 0.00131113),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.0634, 0.4838, 1.755),  # 1
    (1.2729307, 0.8228, None),
    (-8.3100631, 1.8347, 1.84666),
    (-4.1293, 0.3992, 1.456),
    (2.8416, 0.3819, None),  # 5
    (INF, 0.1498, None),
    (2.5557, 1.5536, 1.52855),
    (-1.4512, 0.3992, 1.64049),
    (-3.065, 0.1468, None),
    (3.0872, 1.8073, 1.456),  # 10
    (-1.8957, 0.3992, 1.65412),
    (3.9052801, 0.1497, None),
    (2.1566, 1.9418, 1.52855),
    (-2.9937, 0.3992, 1.755),
    (-6.5717077, 0.2996, None),  # 15
    (2.1584, 1.3306, 1.618),
    (3.1138, 0.4737, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10359618B2/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS)
out["bfl"] = focus(lens)
print(json.dumps(out))
