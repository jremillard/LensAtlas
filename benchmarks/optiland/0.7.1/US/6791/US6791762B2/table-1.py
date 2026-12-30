"""Zoom lens, 18 elements, 29 to 289.53 mm, f/3.5 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d32
    1: (1.698, 20.845, 6.685, 40.055462),
    2: (32.301, 10.646, 2.574, 71.203877),
    3: (57.566, 0.991, 1.117, 89.648898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (33.6256, 5.42142e-06, 9.41353e-09, -7.17372e-11, 5.53524e-13),
    16: (-2.118, -2.13533e-07, 4.22277e-10, 1.10635e-10, -8.53798e-13),
    29: (27.3693, 1.56165e-05, -5.46433e-09, 2.26112e-10, -7.28883e-12),
}  # fmt: skip


def rows(d5, d14, d22, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (178.94, 1.5, 1.84666),  # 1
        (80.58, 6.5, 1.497),
        (-246.99, 0.2, None),
        (60.84, 4.0, 1.7725),
        (157.24, d5, None),  # 5
        (112.15, 0.2, 1.5361),
        (68.35, 0.8, 1.83481),
        (15.9, 5.8, None),
        (-31.95, 0.8, 1.6968),
        (89.3, 0.1, None),  # 10
        (32.92, 4.8, 1.84666),
        (-32.92, 0.8, None),
        (-22.39, 0.9, 1.83481),
        (475.95, d14, None),
        (INF, 0.9, None),  # 15
        (30.74, 0.2, 1.5361),
        (30.74, 4.1, 1.618),
        (1234.19, 0.1, None),
        (29.65, 3.9, 1.497),
        (-4488.15, 0.9, None),  # 20
        (-100.35, 0.8, 1.84666),
        (128.33, d22, None),
        (19.39, 6.2, 1.48749),
        (-104.58, 0.2, None),
        (71.24, 0.8, 1.7725),  # 25
        (16.56, 0.8, None),
        (20.87, 5.0, 1.51823),
        (-68.0, 0.2, 1.5361),
        (-68.0, 0.2, None),
        (66.3, 7.2, 1.54072),  # 30
        (-11.31, 0.8, 1.7725),
        (101.58, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791762B2/table-1")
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
