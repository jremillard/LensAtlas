"""Endoscope objective, 7 elements, 1 mm, f/3.955. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.252845

ASPHERES = {  # surface: K, A4, A6
    16: (0.0, -0.0081344, -0.0046081),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3209, 1.883),  # 1
    (0.6509, 0.2375, None),
    (3.4933, 0.3402, 1.84666),
    (-1.2209, 0.0642, None),
    (INF, 0.0642, None),  # 5
    (-1.0589, 0.1926, 1.80518),
    (1.8453, 0.6739, 1.51633),
    (-0.8431, 0.0642, None),
    (7.6048, 0.1669, 1.84666),
    (2.1084, 0.8665, 1.51633),  # 10
    (-1.5072, 0.1348, None),
    (INF, 0.2567, 1.51633),
    (INF, 0.4493, 1.52),
    (INF, 0.2567, 1.51633),
    (INF, 0.271, None),  # 15
    (2.5636, 0.7381, 1.51633),
    (-117.1271, 0.3087, None),
    (INF, 1.2003, 1.54869),
    (INF, 0.2567, 1.51633),
    (INF, -0.1441727, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-17")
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
lens = build(ROWS, angle=66.499)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
