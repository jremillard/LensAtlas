"""Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18
    1: (0.89, 6.89, 7.0, 40.82084),
    2: (18.665, 4.092, 4.0, 50.00712),
    3: (34.819, 3.0, 1.0, 57.31022),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.3597e-05, 0.0, 0.0),
    8: (0.0, -8.8303e-06, -4.6071e-07, -9.264e-10),
    9: (0.0, 2.2869e-06, 1.8932e-09, -1.5505e-11),
    10: (0.0, 3.1762e-05, 9.4956e-08, 7.3385e-10),
    11: (0.0, -2.9549e-05, -2.0095e-07, -1.8182e-09),
    13: (0.0, -2.1763e-05, -1.5108e-07, -1.2117e-09),
    14: (0.0, 3.6167e-05, 7.6303e-08, -1.4218e-09),
    15: (0.0, -1.4608e-06, 4.097e-08, 2.1406e-10),
    16: (0.0, 5.9524e-06, -3.282e-08, -3.9589e-10),
    17: (0.0, -5.0851e-05, -1.6328e-07, -4.5463e-09),
}  # fmt: skip


def rows(d5, d11, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (77.043, 1.7, 1.84666),  # 1
        (51.0, 8.7, 1.67),
        (832.827, 0.1, None),
        (35.347, 4.0, 1.7725),
        (37.098, d5, None),  # 5
        (27.459, 2.5, 1.7725),
        (10.177, 7.0, None),
        (-122.699, 2.0, 1.7725),
        (25.879, 1.607, None),
        (86.483, 2.0, 1.80518),  # 10
        (-66.698, d11, None),
        (INF, d12, None),
        (13.99, 3.5, 1.5168),
        (-260.05, 1.0, None),
        (118.546, 3.5, 1.5168),  # 15
        (-22.353, 1.0, None),
        (42.106, 2.868, 1.84666),
        (16.572, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-11")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
