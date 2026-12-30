"""Infrared dot projector lens f/2.56, 3.12 mm, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.16  # no value depends on it
DISTANCE = 600.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.10563, 0.01525, 0.0086299, 0.039978, 0.096474, 0.082394),
    7: (1.0342, 0.010738, 0.061301, 0.2267, 0.52872, 0.11756),
    8: (-0.13046, -0.035822, -0.001906, 0.10143, 0.25714, 0.0),
    9: (-0.74496, 0.3017, -0.38235, 1.7018, -32.807, 0.0),
    10: (0.25859, 0.3047, 4.96, -26.959, -94.032, 0.0),
    11: (-0.75435, 1.6966, 3.8749, 12.713, -71.634, 0.0),
    12: (-2.0595, 1.043, -0.59033, 9.4912, -33.674, 31.745),
    13: (0.048649, 0.065163, -0.049635, 0.55285, -0.77856, 1.3971),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.015, None),  # 1
    (INF, 0.26, 1.451),
    (INF, 0.05, None),
    (INF, 0.352, 1.508),
    (INF, 0.08, None),  # 5
    (1.089, 0.443, 1.641),
    (1.798, 0.05, None),
    (0.861, 0.629, 1.536),
    (0.816, 0.445, None),
    (-0.639, 0.3, 1.618),  # 10
    (-0.838, 0.153, None),
    (-1.119, 0.76, 1.618),
    (-0.871, 0.201, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10175493B1/embodiment-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
