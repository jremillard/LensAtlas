"""Zoom lens, 10 elements, 1.15 to 1.86 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d8, d20
    1: (0.61828, 9.87, 1.45),
    2: (0.806452, 4.62, 2.13),
    3: (1.0, 1.38, 2.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.91599e-05, 1.95889e-08, 2.35765e-13, -2.2989e-24),
    2: (0.0, -4.9507e-05, -1.03858e-07, 2.04512e-19, 0.0),
    10: (0.0, -0.000503695, -1.93973e-05, 9.23087e-06, 0.0),
    11: (0.0, 0.000113149, 4.22661e-05, -1.83881e-06, 0.0),
    19: (0.0, 0.000714424, 5.93826e-05, -2.20228e-06, 0.0),
    20: (0.0, 0.00223907, 0.000117517, 3.38135e-07, 5.34043e-18),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (42.218, 1.6, 1.6935),  # 1
        (11.925, 3.07, None),
        (23.944, 2.1, 1.713),
        (4.108, 3.82, None),
        (-9.872, 3.67, 1.9591),  # 5
        (-8.616, 0.24, None),
        (-7.977, 2.0, 1.757),
        (-31.722, d8, None),
        (INF, 0.0, None),
        (-9.823, 2.19, 1.5533),  # 10
        (-6.287, 0.85, None),
        (8.955, 3.65, 1.804),
        (12.723, 1.56, None),
        (17.092, 1.8, 1.9229),
        (5.755, 1.71, 1.5952),  # 15
        (-22.728, 0.1, None),
        (6.69, 2.78, 1.497),
        (-11.749, 0.15, None),
        (20.188, 1.0, 1.5533),
        (99.863, d20, None),  # 20
        (INF, 1.4, 1.5163),
        (INF, 0.33, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10120171B2/embodiment-4")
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
lens = build(table, epd=epd, angle=87.8)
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
