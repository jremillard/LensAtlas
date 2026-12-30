"""Zoom lens, 6 elements, 25.8 to 97 mm, f/4.6 to 9.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d4, d7, d11, d13
    1: (5.6087, 0.49468, 1.39532, 10.93606, 4.9956),
    2: (7.57576, 7.33918, 6.13105, 5.56265, 20.29303),
    3: (10.2105, 14.45283, 10.6289, 1.95054, 46.91614),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.1841, 0.00016352, 6.2157e-07, -1.7728e-10, -8.1699e-11),
    12: (-1.3391, 2.1631e-05, -1.5789e-10, -7.9115e-09, 4.2279e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-27.1166, 1.5, 1.84666),  # 1
        (-77.9057, 0.2762, None),
        (102.594, 2.6646, 1.48749),
        (-32.0143, d4, None),
        (13.278, 1.9957, 1.72825),  # 5
        (20.3381, 4.4624, None),
        (INF, d7, None),
        (-10.2463, 1.2235, 1.80518),
        (-15.4261, 1.2066, None),
        (27.0204, 4.2278, 1.51633),  # 10
        (-12.1006, d11, None),
        (-10.264, 1.5, 1.6968),
        (483.149, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US6014265A/embodiment-9")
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=33.25)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
