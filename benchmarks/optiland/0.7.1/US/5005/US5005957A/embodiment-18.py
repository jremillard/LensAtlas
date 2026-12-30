"""Endoscope objective, 7 elements, 1 mm, f/6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.155039

ASPHERES = {  # surface: K, A6
    3: (0.0, 0.4578),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.12, 1.769),  # 1
    (INF, 0.06, None),
    (2.4002, 0.39, 1.78472),
    (INF, 0.12, 1.58144),
    (0.2856, 0.24, None),  # 5
    (INF, 0.7583, 1.8061),
    (INF, 2.05, 1.8061),
    (-1.2964, 0.09, None),
    (2.4878, 0.9001, 1.60311),
    (-0.9469, 0.3, 1.84666),  # 10
    (-4.1536, 0.8491, None),
    (-0.8161, 0.3, 1.58144),
    (INF, 0.6901, 1.60311),
    (-1.195, 1.083988, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5005957A/embodiment-18")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
lens = build(ROWS, angle=34.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
