"""Endoscope objective, 7 elements, 1 mm, f/3.723. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.268601

ASPHERES = {  # surface: K, A4, A6
    17: (0.0, 0.012395, 0.0058165),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3189, 1.883),  # 1
    (0.6107, 0.236, None),
    (3.6012, 0.338, 1.84666),
    (-1.1958, 0.0638, None),
    (INF, 0.0638, None),  # 5
    (-1.2107, 0.1913, 1.80518),
    (2.0604, 0.6696, 1.51633),
    (-0.8796, 0.0638, None),
    (6.1125, 0.1658, 1.84666),
    (2.0098, 0.861, 1.51633),  # 10
    (-1.6842, 0.1339, None),
    (INF, 0.2551, 1.51633),
    (INF, 0.4464, 1.52),
    (INF, 0.2551, 1.51633),
    (INF, 0.2572, None),  # 15
    (2.4259, 0.7334, 1.51633),
    (-28.7961, 0.3079, None),
    (INF, 1.1926, 1.54869),
    (INF, 0.2551, 1.51633),
    (INF, -0.1476284, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-16")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=66.792)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
