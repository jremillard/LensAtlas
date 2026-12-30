"""Zoom lens, 11 elements, 50 to 34 mm, f/3. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d23
    1: (2.0, 33.022, -0.001893),
    2: (12.189, 17.761, -0.001249),
    3: (27.172, 2.5, -0.000445),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.0, 4.0645e-06, -8.4472e-10, 1.1082e-11, -6.687e-15),
    19: (0.0, 2.252e-06, 4.5221e-10, -1.6144e-13, 9.0748e-16),
}  # fmt: skip


def rows(d6, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (1015.311, 3.3, 1.497),  # 1
        (26.219, 7.3, None),
        (52.039, 4.8, 1.493),
        (58.172, 23.6, None),
        (-25.661, 7.3, 1.62041),  # 5
        (-28.598, d6, None),
        (-394.784, 3.0, 1.80518),
        (92.939, 8.8, 1.67),
        (-92.939, 0.25, None),
        (84.685, 6.2, 1.67),  # 10
        (-318.235, d11, None),
        (INF, 1.8, None),
        (-103.621, 2.7, 1.7545),
        (99.08, 5.5, 1.80518),
        (-228.118, 50.0, None),  # 15
        (496.828, 3.0, 1.84666),
        (53.346, 4.5, None),
        (97.515, 5.5, 1.493),
        (-217.1, 0.3, None),
        (72.872, 15.0, 1.497),  # 20
        (-47.509, 35.529, None),
        (INF, 35.5, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014267A/embodiment-3")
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
