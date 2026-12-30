"""Objective for a capsule endoscope, 4 elements, 0.853 mm, f/2.935. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29063

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.227121, 0.639527, -0.54481),
    4: (0.0, 1.75994, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.0, 0.3, 1.58913),  # 1
    (0.718, 0.05, None),
    (0.6, 0.3, 1.8061),
    (1.791, 0.02, None),
    (INF, 0.0, None),  # 5
    (7.537, 0.3, 1.84666),
    (0.806, 0.4, 1.8061),
    (-0.718, 0.82, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10578853B2/example-14")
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
lens = build(ROWS, angle=82.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
