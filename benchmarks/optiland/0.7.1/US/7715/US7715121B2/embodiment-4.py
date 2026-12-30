"""Zoom lens, 14 elements, 14 to 18 mm, f/4.06 to 4.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d7, d13, d21, d27
    1: (3.44828, 11.87, 15.33, 2.01, 40.309566),
    2: (3.62812, 8.6, 13.58, 7.11, 40.231981),
    3: (3.84615, 5.65, 11.26, 9.87, 42.737241),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.721435, -7.44819e-06, 5.03521e-09, 2.13935e-11, -1.27243e-13),
    27: (0.0, 1.84594e-05, 1.28856e-08, 6.33452e-11, 1.20449e-13),
}  # fmt: skip


def rows(d7, d13, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (55.3327, 3.2, 1.80518),  # 1
        (27.0408, 5.4, None),
        (40.9874, 3.5, 1.58313),
        (15.6816, 9.23, None),
        (98.3656, 7.0, 1.65412),  # 5
        (-39.4491, 1.8, 1.60311),
        (20.2006, d7, None),
        (-107.31, 3.05, 1.72825),
        (-27.3445, 1.14, None),
        (-19.6593, 1.2, 1.60311),  # 10
        (-56.9082, 0.2, None),
        (63.4597, 4.2, 1.51742),
        (-26.5055, d13, None),
        (INF, 4.16, None),
        (-51.7739, 1.0, 1.83481),  # 15
        (34.0735, 0.2, None),
        (21.075, 2.69, 1.5927),
        (-71.2566, 0.2, None),
        (25.0467, 1.0, 1.834),
        (12.3888, 6.43, 1.497),  # 20
        (-27.1084, d21, None),
        (-16.7857, 1.2, 1.834),
        (416.0442, 0.15, None),
        (51.7229, 8.4, 1.497),
        (-19.4338, 0.15, None),  # 25
        (-125.9912, 5.0, 1.58313),
        (-29.9698, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7715121B2/embodiment-4")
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
lens = build(table, epd=epd, angle=57.8)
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
