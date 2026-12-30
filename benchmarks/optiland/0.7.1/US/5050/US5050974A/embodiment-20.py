"""Endoscope objective, 5 elements, 1 mm, f/4.847. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.206313

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.057318, 0.021885, -0.0034067, 0.0),
    12: (-45.7174, 0.0, 0.026922, -0.043239, 0.023067),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2973, 1.883),  # 1
    (1.1731, 0.3746, None),
    (INF, 2.9845, 1.8061),
    (INF, 0.1189, None),
    (2.4507, 0.434, 1.72916),  # 5
    (-4.4018, 0.1189, None),
    (INF, 0.8918, 1.52),
    (INF, 0.8323, None),
    (3.1928, 0.7729, 1.51633),
    (-1.0249, 0.2973, 1.84666),  # 10
    (-1.9712, 0.3158, None),
    (4.2521, 0.6421, 1.72916),
    (INF, 0.8918, 1.54869),
    (INF, 0.2378, 1.51633),
    (INF, -0.1308569, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-20")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
lens = build(ROWS, angle=48.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
