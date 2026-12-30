"""Endoscope objective, 7 elements, 1 mm, f/4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.248139

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.10301, -0.0765, 0.012298),
    9: (0.0, -0.014962, -0.012839, 0.0),
    16: (0.0, -0.014686, 0.0010545, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8935, 0.3446, 1.883),  # 1
    (0.6525, 0.317, None),
    (-13.5877, 0.3653, 1.84666),
    (-1.5462, 0.0689, None),
    (INF, 0.0689, None),  # 5
    (-1.3756, 0.2068, 1.80518),
    (2.5197, 0.7236, 1.51633),
    (-0.87, 0.0689, None),
    (5.4855, 0.1792, 1.84666),
    (1.8708, 0.9304, 1.51633),  # 10
    (-1.7408, 0.1203, None),
    (INF, 0.2757, 1.51633),
    (INF, 0.4824, 1.52),
    (INF, 0.2757, 1.51633),
    (INF, 0.2117, None),  # 15
    (2.3721, 0.8012, 1.51633),
    (20.6589, 0.3086, None),
    (INF, 1.2888, 1.54869),
    (INF, 0.2757, 1.51633),
    (INF, -0.134634, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-23")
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
lens = build(ROWS, angle=60.275)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
