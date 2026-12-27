"""US9448392B2/example-7: zoom lens, 13 elements, 12.62 to 100.96 mm, f/3.74 to 6.37. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23
    1: (12.62, 3.74, 45.475, 0.88, 26.84, 2.0, 5.44),
    2: (35.69, 5.33, None, 15.6, 10.43, 6.78, 12.81),
    3: (100.96, 6.37, None, 32.56, 0.8, 10.9, 14.78),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -3.51589e-05, 4.40664e-07, -4.97029e-09),
    9: (0.0, -5.94813e-05, 3.43562e-07, -5.36428e-09),
    14: (-1.346, 1.41523e-05, 8.88868e-08, 0.0),
    15: (0.0, 3.87382e-05, 0.0, 0.0),
    20: (0.0, -9.93538e-06, 2.73987e-07, -1.76471e-08),
    21: (0.0, 2.05111e-07, 3.94701e-07, -2.18233e-08),
    23: (0.0, 3.14862e-05, -6.13567e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (75.0, 1.2, (1.80518, 25.42)),  # 1
        (41.201, 5.66, (1.55332, 71.68)),
        (277.713, 0.29, None),
        (38.037, 4.07, (1.74264, 50)),
        (103.863, d5, None),  # 5
        (250.308, 1.0, (1.91082, 35.25)),
        (10.862, 5.78, None),
        (-52.001, 1.0, (1.88202, 37.22)),
        (137.953, 0.56, None),
        (39.159, 3.39, (1.94595, 17.98)),  # 10
        (-37.205, 1.0, None),
        (-26.598, 1.0, (1.9506, 32.85)),
        (-169.156, d13, None),
        (14.895, 2.83, (1.58313, 59.38)),
        (-31.596, 2.0, None),  # 15
        (INF, 2.0, None),  # 16: stop
        (16.127, 2.36, (1.54244, 59.25)),
        (-45.326, 1.0, (1.90366, 31.32)),
        (11.394, 0.74, None),
        (16.691, 2.71, (1.497, 81.61)),  # 20
        (-18.315, d21, None),
        (-48.404, 1.0, (1.58313, 59.38)),
        (15.326, d23, None),
        (-90.768, 4.3, (1.54946, 47.66)),
        (-17.71, 13.41, None),  # 25
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9448392B2/example-7")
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
