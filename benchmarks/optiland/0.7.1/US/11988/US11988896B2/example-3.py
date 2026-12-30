"""Camera lens, 7 elements, 6.15697 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.938, -0.015, 0.157, -0.568, 1.317, -2.062, 2.263, -1.781, 1.017, -0.421),
    2: (21.744, -0.029, 0.061, -0.192, 0.509, -0.947, 1.236, -1.155, 0.783, -0.387),
    3: (16.968, -0.072, 0.357, -1.859, 6.711, -16.452, 28.249, -34.785, 31.099, -20.216),
    4: (3.3, 0.008, -0.419, 3.365, -15.787, 49.04, -105.827, 162.932, -181.383, 146.308),
    5: (-88.88, 0.04, -0.68, 4.79, -20.985, 61.511, -125.867, 184.37, -195.763, 150.894),
    6: (95.0, -0.034, 0.155, -1.002, 4.132, -11.323, 21.469, -28.957, 28.193, -19.879),
    7: (-95.0, -0.013, -0.507, 2.983, -10.801, 26.089, -43.941, 52.909, -46.094, 29.079),
    8: (61.516, -0.064, 0.083, -0.302, 0.778, -1.391, 1.759, -1.601, 1.06, -0.51),
    9: (11.931, -0.055, 0.013, 0.041, -0.08, 0.081, -0.055, 0.027, -0.01, 0.003),
    10: (-82.269, -0.07, 0.019, 0.003, 0.0, -0.008, 0.009, -0.005, 0.002, 0.0),
    11: (-6.838, 0.003, -0.016, 0.012, -0.006, 0.002, -0.001, 0.0, 0.0, 0.0),
    12: (-2.326, 0.041, -0.029, 0.011, -0.002, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-4.191, -0.046, -0.004, 0.009, -0.003, 0.001, 0.0, 0.0, 0.0, 0.0),
    14: (-15.83, -0.01, -0.018, 0.012, -0.004, 0.001, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.3083, 0.926279, 1.5459),  # 1
    (9.37212, 0.104074, None),
    (6.871, 0.27, 1.6776),
    (3.86852, 0.363672, None),
    (37.6246, 0.345239, 1.6187),  # 5
    (-99.401, 0.280264, None),
    (37.8645, 0.28, 1.6776),
    (15.8814, 0.730272, None),
    (10.8498, 0.418965, 1.5704),
    (6.30204, 0.390733, None),  # 10
    (2.75753, 0.826713, 1.5459),
    (18.53, 0.760994, None),
    (-14.6467, 0.49, 1.5459),
    (3.14982, 0.339027, None),
    (INF, 0.21, 1.5183),  # 15
    (INF, 0.463769, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11988896B2/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
