"""Zoom lens, 16 elements, 9.3 to 29.1 mm, f/1.8 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d13, d25, d27, d29
    1: (1.0, 19.2, 1.6, 5.2, 9.8),
    2: (13.9, 4.9, 1.6, 5.2, 17.2),
    3: (23.9, 1.2, 1.6, 10.08, 17.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 6.79e-05, -4.38e-07, 3.57e-09, -1.72e-11, 3.66e-14),
    5: (0.0, 3.02e-05, -1.77e-07, 2.51e-09, 2.36e-11, 0.0),
    13: (0.0, -1.03e-05, -1.42e-07, 2e-09, -1.18e-11, 0.0),
    15: (0.0, 1.6e-05, 1.53e-08, 4.77e-09, 0.0, 0.0),
    16: (0.0, 9.01e-05, 4.44e-09, 5.55e-09, 0.0, 0.0),
    25: (0.0, 2.01e-05, -2.52e-07, 4.9e-09, -3.5e-11, 0.0),
    27: (0.0, -1.52e-05, 2.25e-07, -5.15e-09, 4.7e-11, 0.0),
}  # fmt: skip


def rows(d3, d13, d25, d27, d29):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (43.371, 1.6, 1.94595),  # 1
        (32.926, 6.9, 1.795),
        (140.257, d3, None),
        (175.52, 1.5, 1.8208),
        (10.809, 7.48, None),  # 5
        (-15.455, 0.92, 2.001),
        (-20.858, 0.28, None),
        (-101.287, 0.8, 1.804),
        (38.949, 0.0, None),
        (36.831, 4.78, 1.84666),  # 10
        (-25.842, 0.94, None),
        (-14.557, 0.92, 1.80139),
        (-25.88, d13, None),
        (INF, 1.2, None),
        (18.69, 3.57, 1.497103),  # 15
        (-63.173, 0.78, None),
        (42.863, 3.79, 1.80809),
        (-17.82, 1.0, 1.79504),
        (28.455, 2.21, None),
        (-54.464, 0.9, 1.80809),  # 20
        (34.705, 4.33, 1.49782),
        (-16.135, 0.5, None),
        (21.394, 0.8, 2.001),
        (17.003, 3.74, 1.55332),
        (-60.926, d25, None),  # 25
        (29.947, 0.8, 1.4971),
        (14.925, d27, None),
        (29.674, 1.9, 1.49782),
        (96.0, d29, None),
        (INF, 0.5, 1.5168),  # 30
        (INF, 1.11, None),
        (INF, 1.59, 1.5168),
        (INF, 0.3, None),
        (INF, 0.7, 1.5168),
        (INF, 0.7, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10409043B2/example-3")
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
