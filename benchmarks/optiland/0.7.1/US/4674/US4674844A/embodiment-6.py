"""Wide-angle lens, 6 elements, 1 mm, f/3.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.296736

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.058567),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2753, 1.51633),  # 1
    (0.7513, 1.4662, None),
    (2.3609, 0.5507, 1.5927),
    (-1.0953, 0.2203, 1.834),
    (-2.7689, 0.0551, None),  # 5
    (INF, 0.0551, None),
    (2.394, 0.6057, 1.62041),
    (-0.5884, 0.2203, 1.80518),
    (-1.1177, 0.8941, None),
    (-0.6526, 0.2753, 1.84666),  # 10
    (-0.9566, 0.670087, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US4674844A/embodiment-6")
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
lens = build(ROWS, angle=49.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
