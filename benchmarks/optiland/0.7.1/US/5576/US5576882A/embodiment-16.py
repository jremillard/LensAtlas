"""Endoscope objective, 25 elements, -59.412 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    41: (0.0, -0.0011862, 0.00041175, 0.0011181),
    42: (0.0, -0.00020967, 0.0014746, 0.0015758),
    44: (0.0, -0.0024214, -0.0041429, -0.0053626),
    45: (0.0, 0.010162, -4.4735e-05, -3.5661e-05),
    46: (0.0, 0.0078186, 6.6163e-05, 1.8169e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.7682),  # 1
    (INF, 0.2, 1.788),
    (0.629, 0.3, None),
    (INF, 1.9797, 1.788),
    (INF, 3.0203, 1.788),  # 5
    (-2.439, 0.1, None),
    (4.311, 1.41, 1.64),
    (-1.842, 1.03, 1.84666),
    (-7.094, 1.74, None),
    (-1.877, 0.59, 1.72825),  # 10
    (-6.923, 1.03, 1.7725),
    (-2.439, 4.1, None),
    (11.375, 24.0, 1.62004),
    (INF, 1.69, None),
    (15.456, 2.65, 1.6516),  # 15
    (-3.492, 1.35, 1.8061),
    (-7.8, 2.81, None),
    (INF, 24.0, 1.62004),
    (-11.375, 4.0, None),
    (11.375, 24.0, 1.62004),  # 20
    (INF, 1.69, None),
    (15.456, 2.65, 1.6516),
    (-3.492, 1.35, 1.8061),
    (-7.8, 2.81, None),
    (INF, 24.0, 1.62004),  # 25
    (-11.375, 4.0, None),
    (11.375, 24.0, 1.62004),
    (INF, 1.69, None),
    (15.456, 2.65, 1.6516),
    (-3.492, 1.35, 1.8061),  # 30
    (-7.8, 2.81, None),
    (INF, 24.0, 1.62004),
    (-11.375, 14.206, None),
    (15.397, 0.9, 1.78472),
    (5.803, 2.9, 1.67003),  # 35
    (-14.858, 1.5, None),
    (INF, 3.0, 1.7682),
    (INF, 5.79, None),
    (INF, 1.0, 1.51633),
    (INF, 3.2868, None),  # 40
    (7.5527, 2.27, 1.713),
    (-7.8922, 1.78, None),
    (-3.1644, 1.47, 1.7552),
    (9.9503, 9.3927, None),
    (-5.5256, 1.9, 1.5927),  # 45
    (-3.6973, 28.236, None),
    (15.397, 0.9, 1.72825),
    (5.803, 2.9, 1.67003),
    (-14.858, 1.5, None),
    (INF, 3.0, 1.7682),  # 50
    (INF, -23388.2, None),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576882A/embodiment-16")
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
