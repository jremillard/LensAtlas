"""Endoscope objective, 8 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.013321, -0.0010218, 3.8431e-05),
    10: (-1.4609, 0.00037605, 0.00057002, 9.8785e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.6554, 1.51633),  # 1
    (1.2289, 0.6882, None),
    (INF, 0.8193, 1.84666),
    (-2.4578, 0.4916, 1.72916),
    (INF, 0.1639, None),  # 5
    (-8.8535, 0.4916, 1.84666),
    (4.812, 1.147, 1.72916),
    (-2.0374, 0.1639, None),
    (INF, 1.4747, 1.56384),
    (-1.9662, 0.4096, None),  # 10
    (4.4073, 1.9662, 1.72916),
    (-2.6217, 0.8894, 1.84666),
    (INF, -1.46906e-05, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5087989A/embodiment-6")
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
lens = build(ROWS, angle=75.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
