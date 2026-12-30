"""Camera lens, 8 elements, 35.863 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d5, d9, d16
    1: (3.5863, 7.33728, 8.77498, 38.02739),
    2: (3.57578, 6.24723, 8.55697, 39.33545),
    3: (3.52679, 1.09482, 7.52649, 45.51834),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (322.5315, -1.1761e-05, -7.7751e-09, 3.1745e-11),
}  # fmt: skip


def rows(d5, d9, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (288.3227, 2.0, 1.804),  # 1
        (36.4653, 10.25, None),
        (-529.3405, 15.85, 1.5168),
        (42.7147, 10.5, 1.816),
        (-108.9838, d5, None),  # 5
        (INF, 0.0, None),
        (43.202, 10.3, 1.882997),
        (-58.6098, 2.0, 1.71736),
        (65.8121, d9, None),
        (INF, 6.0, None),  # 10
        (-27.7348, 2.3, 1.84666),
        (131.7181, 1.8, None),
        (-285.66, 7.3, 1.6935),
        (-42.1982, 0.1, None),
        (347.7121, 7.5, 1.7481),  # 15
        (-31.1227, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7663816B2/example-3")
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
lens = build(table, epd=epd, angle=31.63)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
