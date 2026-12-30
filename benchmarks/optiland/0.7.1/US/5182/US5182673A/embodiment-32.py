"""Zoom lens, 9 elements, 36 to 101.998 mm, f/2.79 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (27.867, 7.135926),
    2: (10.886, 16.75485),
    3: (0.8, 32.93897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.72687, -4.71044e-06, -1.87939e-08, -3.43989e-10, -3.30003e-13),
    15: (-0.735749, -1.89956e-05, 1.99939e-08, -7.55682e-10, 3.13668e-12),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-75.718, 0.8, 1.883),  # 1
        (31.613, 0.854, None),
        (33.068, 4.443, 1.78472),
        (814.262, d4, None),
        (20.278, 6.324, 1.53256),  # 5
        (-39.688, 3.415, 1.788),
        (-61.881, 1.0, None),
        (INF, 1.0, None),
        (24.36, 4.096, 1.55671),
        (-27.498, 1.0, 1.84666),  # 10
        (53.547, 16.539, None),
        (124.097, 7.596, 1.7552),
        (-12.399, 1.0, 1.883),
        (-96.981, 5.853, None),
        (-12.455, 1.2, 1.6516),  # 15
        (-37.922, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-32")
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
