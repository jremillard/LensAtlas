"""Zoom lens, 11 elements, 28.8 to 82.5 mm, f/3.4 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d17, d21
    1: (11.3636, 0.9921, 10.9028, 9.698551),
    2: (5.3643, 6.9914, 4.3844, 29.689988),
    3: (1.3643, 10.9914, 0.3685, 59.716792),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.754e-06, -3.064e-08, -3.25e-10, 6.231e-13),
}  # fmt: skip


def rows(d4, d11, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (30.5677, 1.5, 1.80411),  # 1
        (12.1148, 3.2, None),
        (14.4438, 2.4, 1.80518),
        (21.859, d4, None),
        (143.421, 1.4, 1.79668),  # 5
        (-83.1373, 0.1, None),
        (14.4316, 2.4, 1.65844),
        (63.7974, 1.0, 1.80518),
        (14.4998, 2.0, None),
        (-15.5241, 1.3, 1.62041),  # 10
        (-13.8603, d11, None),
        (INF, 2.1, None),
        (47.9343, 3.3, 1.54739),
        (-8.3348, 1.0, 1.80384),
        (-14.0449, 1.1, None),  # 15
        (-8.6868, 1.6, 1.74443),
        (-9.3679, d17, None),
        (-24.8342, 2.0, 1.80518),
        (-16.6686, 4.0, None),
        (-14.6764, 1.2, 1.84042),  # 20
        (-426.1521, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5406416A/embodiment-1")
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
