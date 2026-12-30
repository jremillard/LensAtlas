"""Endoscope objective, 7 elements, 1 mm, f/3.821. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.261712

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.027612, -0.0029431),
    16: (0.0, -0.01399, -0.0037958),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.7641, 0.3318, 1.883),  # 1
    (0.5903, 0.2455, None),
    (3.2669, 0.3517, 1.84666),
    (-1.3331, 0.0664, None),
    (INF, 0.0664, None),  # 5
    (-1.2398, 0.1991, 1.80518),
    (1.7384, 0.6967, 1.51633),
    (-0.8023, 0.0664, None),
    (7.1278, 0.1725, 1.84666),
    (1.7921, 0.8958, 1.51633),  # 10
    (-1.6209, 0.1393, None),
    (INF, 0.2654, 1.51633),
    (INF, 0.4645, 1.52),
    (INF, 0.2654, 1.51633),
    (INF, 0.2554, None),  # 15
    (2.5348, 0.6172, 1.51633),
    (-35.561, 0.2346, None),
    (INF, 1.2409, 1.54869),
    (INF, 0.2654, 1.51633),
    (INF, -0.1387154, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-19")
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
lens = build(ROWS, angle=59.989)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
