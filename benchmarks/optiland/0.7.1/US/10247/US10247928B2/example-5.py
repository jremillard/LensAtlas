"""US10247928B2/example-5: zoom lens, 11 elements, 3.4 to 11.03 mm, f/1.9 to 3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d22
    1: (3.4, 1.9, 45.875, 25.43, 2.2, 2.2, 2.25),
    2: (7.45, 3.0, None, 13.2, 3.47, 14.27, 1.15),
    3: (16.33, 4.27, None, 2.1, 14.15, 15.07, 0.76),
    4: (5.03, 2.42, None, 19.26, 2.28, 8.93, 1.62),
    5: (11.03, 3.62, None, 7.38, 6.65, 17.15, 0.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.67636e-04, 1.45795e-05, -1.35681e-07, 6.56469e-10),
    4: (0.0, -6.60704e-04, 1.63425e-05, -1.12613e-07, 0.0),
    10: (0.0, -1.81243e-05, 1.1193e-07, 0.0, 0.0),
    11: (0.0, 1.00711e-04, 0.0, 0.0, 0.0),
    21: (0.0, -4.5017e-04, 1.54361e-05, -3.77395e-07, 0.0),
    22: (0.0, 5.14215e-04, 1.2925e-05, -4.33391e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (21.828, 1.0, (1.7432, 49.34)),  # 1
        (8.493, 2.63, None),
        (15.385, 1.2, (1.7432, 49.34)),
        (9.19, 5.72, None),
        (-14.127, 0.5, (1.66672, 48.32)),  # 5
        (43.14, 0.59, None),
        (37.628, 3.2, (1.94595, 17.98)),
        (-61.446, d8, None),
        (INF, 0.4, None),  # 9: stop
        (17.806, 4.95, (1.7432, 49.34)),  # 10
        (-34.544, 3.05, None),
        (50.595, 0.5, (1.84666, 23.78)),
        (10.906, 4.66, (1.497, 81.54)),
        (-13.576, d14, None),
        (570.648, 0.5, (1.497, 81.54)),  # 15
        (12.371, d16, None),
        (8.674, 1.52, (1.91082, 35.25)),
        (14.437, 0.96, None),
        (-74.625, 0.5, (1.715, 37)),
        (7.909, 1.22, None),  # 20
        (9.461, 4.0, (1.575, 55.8)),
        (-7.949, d22, None),
        (INF, 1.32, (1.51633, 64.14)),
        (INF, 0.84, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10247928B2/example-5")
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
