"""Endoscope objective, 7 elements, 1 mm, f/3.826. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26137

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.03302, -0.0078286),
    16: (0.0, -0.014437, -0.0024025),
    17: (0.0, 0.00099295, -0.00084124),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.3216, 0.3322, 1.883),  # 1
    (0.5839, 0.2458, None),
    (3.2317, 0.3522, 1.84666),
    (-1.347, 0.0664, None),
    (INF, 0.0664, None),  # 5
    (-1.2449, 0.1993, 1.80518),
    (1.6804, 0.6977, 1.51633),
    (-0.7957, 0.0664, None),
    (7.0988, 0.1728, 1.84666),
    (1.7664, 0.897, 1.51633),  # 10
    (-1.6196, 0.1395, None),
    (INF, 0.2658, 1.51633),
    (INF, 0.4651, 1.52),
    (INF, 0.2658, 1.51633),
    (INF, 0.2543, None),  # 15
    (2.5285, 0.6264, 1.51633),
    (-54.0626, 0.2414, None),
    (INF, 1.2425, 1.54869),
    (INF, 0.2658, 1.51633),
    (INF, -0.1397073, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US5050974A/embodiment-22")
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
