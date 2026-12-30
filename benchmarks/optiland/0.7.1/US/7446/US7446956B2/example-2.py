"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.86 to 5.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d16
    1: (1.2025, 16.9853, 3.98625, 0.540187),
    2: (2.20001, 7.37241, 8.6348, 0.54034),
    3: (4.12498, 1.96446, 17.60567, 0.540825),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8386, 0.00024635, 2.7392e-06, -1.2714e-07, 1.0231e-09),
    3: (-0.9408, 0.0001486, 0.0, 0.0, 0.0),
    6: (-0.6099, -6.4866e-05, 0.0, 0.0, 0.0),
    13: (3.9245, -8.5564e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (66.4286, 1.1, 1.8208),  # 1
        (5.2196, 2.85, None),
        (12.5754, 1.75, 1.9068),
        (32.0968, d4, None),
        (INF, 0.4, None),  # 5
        (5.8236, 1.65, 1.6935),
        (-73.164, 0.3, None),
        (8.744, 1.7, 1.755),
        (-10.7157, 0.6, 1.85026),
        (3.9312, 0.75, None),  # 10
        (17.4699, 1.3, 1.51823),
        (-28.9368, d12, None),
        (18.0, 1.7, 1.49782),
        (-27.4095, 3.30628, None),
        (INF, 0.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7446956B2/example-2")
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
lens = build(table, epd=epd, angle=38.7)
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
