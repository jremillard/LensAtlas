"""Zoom lens, 15 elements, 16.48 to 29.1 mm, f/4.35 to 5.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d10, d26
    1: (3.78851, 22.85014, 38.262178),
    2: (4.66926, 8.59216, 51.331485),
    3: (5.12324, 3.11601, 60.194975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (12.2493, 1.31283e-06, 1.06752e-09, 1.38001e-13, -8.11754e-16, 1.0966e-18),
    2: (-1.2095, -5.86923e-06, -7.67156e-09, -1.78993e-11, -5.48129e-14, 2.8144e-16),
    5: (-1.0, 2.47964e-05, 2.84299e-08, 1.25579e-10, -1.7274e-13, -2.104e-15),
}  # fmt: skip


def rows(d10, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (153.3543, 3.0, 1.74443),  # 1
        (15.3606, 11.0, None),
        (236.832, 3.0, 1.5168),
        (70.0, 1.0, 1.55389),
        (3985.5156, 4.5, None),  # 5
        (-67.6319, 2.0, 1.816),
        (15.1899, 7.5, 1.60342),
        (43.375, 0.1, None),
        (27.7464, 5.5, 1.71736),
        (-157.9244, d10, None),  # 10
        (49.1344, 1.0, 1.804),
        (16.8331, 2.5, 1.5168),
        (146.9875, 0.1, None),
        (25.6591, 2.5, 1.49782),
        (599.0698, 6.00001, None),  # 15
        (INF, 0.7, None),
        (29.3063, 2.5, 1.49782),
        (-61.3653, 4.6, None),
        (-50.5351, 8.0, 1.744),
        (-67.6742, 2.0, None),  # 20
        (-79.7962, 1.0, 1.755),
        (18.3139, 5.0, 1.51823),
        (-20.4715, 0.1, None),
        (-60.2074, 5.5, 1.49782),
        (-12.2737, 1.0, 1.83481),  # 25
        (-31.7192, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8830592B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=53.12)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
