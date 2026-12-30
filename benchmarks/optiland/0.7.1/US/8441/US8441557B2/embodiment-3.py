"""Zoom lens, 14 elements, 2.336 to 63.221 mm, f/1.89 to 3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.12  # no value depends on it

POSITIONS = {  # d9, d14, d17, d21
    1: (0.72, 22.595, 7.164, 2.098),
    2: (15.364, 7.951, 4.069, 5.193),
    3: (22.515, 0.8, 7.198, 2.064),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.0012, 0.000135, -6.34e-06, 1.29e-07),
    11: (0.0, -0.0018, 0.000147, -5.97e-06, 2.29e-07),
    16: (0.0, -0.000134, -4.5e-06, 2.79e-07, 0.0),
    17: (0.0, -9.29e-05, -1.97e-06, 2.68e-07, 0.0),
    18: (0.0, -0.000349, -1.66e-06, 8.15e-08, -2.3e-09),
    23: (0.0, -0.000151, -0.000219, 4.4e-05, -2.97e-06),
    24: (0.0, 0.000498, -0.000196, 3.18e-05, -9.23e-07),
    25: (0.0, 0.00391, -0.000321, 4.64e-05, -1.02e-06),
}  # fmt: skip


def rows(d9, d14, d17, d21):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (-82.587, 0.9, 1.923),  # 1
        (57.388, 1.866, None),
        (74.654, 1.214, 1.946),
        (76.747, 3.081, 1.618),
        (-51.331, 0.15, None),  # 5
        (63.207, 2.1, 1.911),
        (-143.149, 0.15, None),
        (21.458, 2.034, 1.62),
        (48.659, d9, None),
        (35.321, 0.6, 1.806),  # 10
        (5.274, 1.763, None),
        (-6.235, 0.4, 1.883),
        (10.683, 1.372, 1.946),
        (-21.931, d14, None),
        (INF, 1.1, None),  # 15
        (17.73, 2.406, 1.583),
        (-27.21, d17, None),
        (9.916, 1.392, 1.694),
        (INF, 0.451, 1.923),
        (14.522, 1.597, 1.497),  # 20
        (-11.065, d21, None),
        (-58.554, 1.496, 1.729),
        (6.046, 2.788, None),
        (5.609, 2.795, 1.497),
        (-9.507, 1.329, None),  # 25
        (INF, 1.01, 1.552),
        (INF, 0.25, None),
        (INF, 0.5, 1.517),
        (INF, 0.53, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8441557B2/embodiment-3")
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
