"""Zoom lens, 4 elements, 9 to 18 mm, f/3.5 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3

POSITIONS = {  # entrance pupil diameter, d2, d3, d9
    1: (2.24989, 42.305, 8.855, 16.621646),
    2: (2.99983, 24.518, 7.585, 17.891446),
    3: (4.49975, 8.0, 5.045, 20.431157),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -1.4187e-05, 2.1916e-07, -8.0249e-09),
    9: (0.0, 9.7388e-05, 2.0677e-06, -9.2816e-08),
}  # fmt: skip


def rows(d2, d3, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (19.2227, 2.0, 1.6968),  # 1
        (10.919, d2, None),
        (INF, d3, None),
        (10.7105, 3.7453, 1.788),
        (-43.628, 1.1252, None),  # 5
        (-10.1391, 0.7777, 1.7847),
        (17.2459, 1.0314, None),
        (-50.0583, 2.217, 1.804),
        (-8.3168, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US4999007A/embodiment-4")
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
lens = build(table, epd=epd, angle=24.5)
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
