"""US9588324B2/example-12: zoom lens, 9 elements, 14.75 to 41.59 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d17
    1: (14.75, 3.6, 40.515, 0.7, 12.99, 5.69, 2.58),
    2: (24.77, 4.8, None, 4.2, 8.06, 1.81, 13.92),
    3: (41.59, 5.8, None, 10.46, 0.7, 1.88, 23.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.69474e-05, 1.34978e-07, 0.0),
    9: (0.225, 1.34693e-04, 8.09853e-07, 0.0),
    14: (0.0, 9.07844e-05, 1.71338e-06, 0.0),
    15: (0.0, 1.53936e-04, -1.18712e-06, -2.23432e-09),
    16: (0.0, 8.2256e-06, -3.19814e-06, 0.0),
    17: (0.0, -1.39032e-04, 8.36251e-07, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (57.828, 0.8, (1.85026, 32.27)),  # 1
        (40.397, 3.0, (1.497, 81.54)),
        (131.245, d3, None),
        (-1143.65, 1.0, (1.72903, 54.04)),
        (12.308, 4.13, None),  # 5
        (14.638, 2.28, (1.63493, 23.9)),
        (23.825, d7, None),
        (10.979, 3.35, (1.7432, 49.34)),
        (140.486, 1.0, None),
        (INF, 1.0, None),  # 10: stop
        (36.575, 0.8, (1.90366, 31.32)),
        (7.739, 4.11, (1.497, 81.61)),
        (-11.792, d13, None),
        (-20.401, 2.58, (1.63493, 23.9)),
        (-11.697, 2.5, None),  # 15
        (-8.584, 1.0, (1.53071, 55.69)),
        (40.689, d17, None),
        (INF, 3.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-12")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
