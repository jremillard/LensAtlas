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
    1: (0.0, 0.020752, -0.0024468, 0.00025107),
    10: (-2.3114, -0.0047686, 0.002803, -0.00028628),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.6019, 0.7922, 1.51633),  # 1
    (1.1795, 0.933, None),
    (INF, 0.9682, 1.84666),
    (-2.8675, 0.5281, 1.72916),
    (INF, 0.176, None),  # 5
    (-46.4859, 0.7042, 1.84666),
    (2.8167, 1.5844, 1.72916),
    (-2.52, 0.176, None),
    (11.4722, 1.5844, 1.56384),
    (-1.7604, 0.4401, None),  # 10
    (11.9467, 1.9364, 1.72916),
    (-2.8167, 0.7042, 1.84666),
    (INF, 9.4235e-06, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5087989A/embodiment-5")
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
