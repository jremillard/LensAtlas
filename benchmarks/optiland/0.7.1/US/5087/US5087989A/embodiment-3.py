"""Endoscope objective, 7 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.4

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.012093, -0.00026078),
    10: (-0.7409, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.0564, 0.6194, 1.51633),  # 1
    (1.1808, 0.8258, None),
    (4.5076, 0.9635, 1.84666),
    (-1.927, 0.4129, 1.72916),
    (1.2597, 0.2065, None),  # 5
    (INF, 0.0275, None),
    (INF, 0.9635, 1.6968),
    (-2.7929, 0.1376, None),
    (INF, 1.6517, 1.56384),
    (-1.3976, 0.3441, None),  # 10
    (2.5318, 2.3399, 1.51633),
    (-2.3399, 0.9635, 1.84666),
    (INF, -4.116712e-05, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5087989A/embodiment-3")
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
