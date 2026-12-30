"""Endoscope objective, 6 elements, 1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.454545

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.041617, -0.0084961, 0.00091618),
    9: (-1.151, 0.0049519, 0.0061943, -0.0013154),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.694, 0.5954, 1.51633),  # 1
    (0.9778, 0.6219, None),
    (INF, 1.0586, 1.84666),
    (INF, 0.1323, None),
    (7.2697, 0.5293, 1.84666),  # 5
    (1.9319, 1.1909, 1.72916),
    (-2.7086, 0.1323, None),
    (INF, 1.4555, 1.56384),
    (-1.5878, 0.3308, None),
    (5.5336, 1.8525, 1.72916),  # 10
    (-2.1806, 1.1247, 1.84666),
    (INF, -0.0003760499, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5087989A/embodiment-4")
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
