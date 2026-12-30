"""Zoom lens, 8 elements, 28.83 to 83.185 mm, f/4.85 to 11.74. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d16
    1: (2.56, 7.62, 6.8),
    2: (5.98, 4.22, 17.08),
    3: (10.76, 0.47, 44.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.311, -0.000327846, 1.20306e-05, -1.48707e-06, 6.31428e-08),
    12: (1.739, 0.000258469, 2.95893e-06, -4.46409e-08, 9.03587e-10),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (12.555, 2.63, 1.72),  # 1
        (37.062, 1.12, None),
        (42.992, 1.0, 1.84666),
        (16.991, d4, None),
        (INF, 0.64, None),  # 5
        (-10.437, 1.48, 1.755),
        (-30.788, 0.2, None),
        (20.108, 2.41, 1.48749),
        (-20.108, 0.36, None),
        (-78.803, 2.88, 1.56384),  # 10
        (-11.171, d11, None),
        (-13.568, 0.3, 1.52288),
        (-16.864, 2.38, 1.71736),
        (-12.445, 1.6, None),
        (-9.75, 1.28, 1.72916),  # 15
        (-148.857, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6307684B1/embodiment-1")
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
