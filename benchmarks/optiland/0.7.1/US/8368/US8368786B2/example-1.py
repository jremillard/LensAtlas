"""Miniature camera lens, 6 elements, 3.704 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.19  # no value depends on it
DISTANCE = 1456.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.305958, -0.0130816, -0.00381369, -0.00705497, -0.0152999, 0.0),
    4: (20.2241, 0.0210611, -0.171489, 0.518291, -0.83128, 0.0),
    5: (5.15349, -0.00146432, 0.0741202, 0.320063, -0.356834, 0.0411694),
    8: (2.05378, -0.0435175, 0.0880698, 0.0560302, 0.00174354, -0.0120205),
    9: (0.0324213, -0.292113, 0.12251, -0.00335706, -0.00741606, 0.00119605),
    12: (-6.34748, -0.0961452, 0.02679, -0.00667033, 0.000892508, -1.39287e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.252, 0.25, 1.52),  # 1
    (INF, 0.5, 1.474),
    (INF, 0.05, 1.52),
    (4.909, 0.442, None),
    (-1.885, 0.05, 1.52),  # 5
    (INF, 0.5, 1.474),
    (INF, 0.25, 1.52),
    (-2.175, 0.424, None),
    (3.265, 0.156, 1.52),
    (INF, 0.5, 1.474),  # 10
    (INF, 0.088, 1.55),
    (1.551, 0.531, None),
    (INF, 0.5, 1.51633),
    (INF, 0.054, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8368786B2/example-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f_b1"] = focal_length(build(ROWS[0:4], first=1))
out["f_b2"] = focal_length(build(ROWS[4:8], first=5))
out["f_b3"] = focal_length(build(ROWS[8:12], first=9))
print(json.dumps(out))
