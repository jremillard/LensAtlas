"""Endoscope objective, 16 elements, 1 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.10402, 0.0068546, -7.9544e-05, 0.0),
    21: (0.0, 0.0, -0.0013817, 0.0004499, -0.00036433),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3981, 1.883),  # 1
    (1.8193, 1.309, None),
    (-72.8908, 0.2807, 1.883),
    (2.7932, 0.7149, None),
    (-5.6555, 0.2276, 1.72),  # 5
    (-11.5634, 1.1766, None),
    (-27.6215, 0.2352, 1.883),
    (3.2495, 1.214, 1.65128),
    (-3.3711, 1.7377, None),
    (-8.2722, 0.6337, 1.883),  # 10
    (-1.8539, 0.5996, 1.67003),
    (7.652, 1.6012, None),
    (8.7536, 1.0061, 1.58144),
    (-1.4719, 0.3642, 1.883),
    (-5.6501, 0.3036, None),  # 15
    (INF, 0.4403, None),
    (16.7439, 0.3111, 1.883),
    (3.2671, 0.9105, 1.64769),
    (8.5524, 0.6829, None),
    (-5.9879, 0.6829, 1.57309),  # 20
    (-2.5176, 0.1517, None),
    (INF, 0.3794, 1.51633),
    (INF, 0.9105, None),
    (11.6419, 1.0622, 1.53256),
    (-2.7238, 0.3794, 1.84666),  # 25
    (-4.566, 0.0759, None),
    (5.352, 1.1988, 1.72916),
    (-5.352, 0.3794, 1.72825),
    (3.6897, 1.1229, None),
    (INF, 1.9499, 1.54869),  # 30
    (INF, 1.1381, 1.51633),
    (INF, 5.8558, 1.695),
    (INF, 0.0015, None),
    (INF, 0.8209, 1.695),
    (INF, 0.0012, None),  # 35
    (INF, 0.3794, 1.51633),
    (INF, -0.136378, None),  # 37
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-20")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
