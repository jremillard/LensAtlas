"""Endoscope objective, 7 elements, 1 mm, f/3.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.253807

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.02725, 0.0038296, -0.0074369),
    17: (0.0, 0.025928, 0.0032364, -8.3863e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.185, 0.3268, 1.883),  # 1
    (0.564, 0.2418, None),
    (3.1632, 0.3464, 1.84666),
    (-1.2492, 0.0654, None),
    (INF, 0.0654, None),  # 5
    (-1.1727, 0.1961, 1.80518),
    (1.9701, 0.6863, 1.51633),
    (-0.8505, 0.0654, None),
    (6.8599, 0.1669, 1.84666),
    (1.9087, 0.8824, 1.51633),  # 10
    (-1.6859, 0.1373, None),
    (INF, 0.2614, 1.51633),
    (INF, 0.4575, 1.52),
    (INF, 0.2614, 1.51633),
    (INF, 0.2553, None),  # 15
    (2.368, 0.7516, 1.51633),
    (-23.8332, 0.3154, None),
    (INF, 1.2222, 1.54869),
    (INF, 0.2614, 1.51633),
    (INF, -0.143185, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-18")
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
lens = build(ROWS, angle=59.718)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
