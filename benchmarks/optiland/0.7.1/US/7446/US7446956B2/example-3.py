"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.86 to 5.66. Optiland 0.7.1.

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
    1: (1.2025, 15.03371, 4.85236, 0.885339),
    2: (2.20001, 6.66824, 10.19407, 0.885508),
    3: (4.12499, 1.96205, 20.50264, 0.886033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.85, 0.00021949, 7.0941e-06, -2.359e-07, 3.6597e-09),
    3: (1.2992, -1.2309e-05, 0.0, 0.0, 0.0),
    6: (-0.5645, -1.0143e-05, 0.0, 0.0, 0.0),
    13: (0.969, -0.0001074, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (65.0, 1.1, 1.8208),  # 1
        (4.5216, 2.5, None),
        (11.5186, 1.75, 1.9068),
        (34.176, d4, None),
        (INF, 0.4, None),  # 5
        (5.7975, 1.65, 1.6935),
        (119.2231, 0.3, None),
        (9.9279, 1.7, 1.816),
        (-12.4084, 0.6, 1.90366),
        (4.3266, 0.7, None),  # 10
        (11.5176, 1.3, 1.51823),
        (-17.4568, d12, None),
        (11.5, 1.7, 1.456),
        (-1250.3048, 3.24257, None),
        (INF, 0.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7446956B2/example-3")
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
lens = build(table, epd=epd, angle=38.65)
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
