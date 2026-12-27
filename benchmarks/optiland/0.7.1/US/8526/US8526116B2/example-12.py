"""US8526116B2/example-12: zoom lens, 13 elements, 5.06 to 48.6 mm, f/3.88 to 7.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d21, d24
    1: (5.06, 3.88, 40.355, 0.4, 13.44, 10.73, 3.11, 1.44),
    2: (14.0, 5.22, None, 6.31, 7.53, 5.32, 4.9, 5.05),
    3: (48.6, 7.11, None, 13.34, 0.5, 0.5, 8.75, 6.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -5.51597e-05, -5.93424e-07, -3.06482e-08, -2.95236e-10, 1.55158e-12),
    6: (0.0, -4.67636e-05, -1.85116e-06, 4.20573e-08, -7.69147e-10, 3.11932e-12),
    7: (0.0, -4.21268e-05, -6.90827e-06, 4.93793e-08, 6.78499e-10, 0.0),
    8: (0.0, -6.67998e-06, -7.06231e-06, 3.55063e-08, 4.25469e-10, 0.0),
    9: (0.0, -5.25607e-04, 3.92657e-05, -1.66551e-06, 2.85514e-08, 1.64766e-10),
    10: (0.0, -6.21457e-04, 4.26694e-05, -1.97602e-06, 5.57693e-08, 0.0),
    16: (0.0, -7.98458e-05, -6.1473e-07, 1.15974e-07, 6.44765e-09, 0.0),
    17: (0.0, 1.97018e-04, -5.03979e-06, 3.91512e-07, -6.94698e-09, 0.0),
    25: (0.0, 1.58864e-03, -1.45221e-05, -4.61592e-07, -1.02889e-08, 0.0),
    26: (0.0, 2.32294e-03, -5.35811e-05, 8.70541e-07, -3.15216e-08, 0.0),
}  # fmt: skip


def rows(d8, d14, d15, d21, d24):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (-98.334, 0.5, (1.91082, 35.25)),  # 1
        (20.48, 1.95, None),
        (INF, 13.0, (2.001, 29.14)),
        (INF, 0.2, None),
        (21.44, 2.66, (1.4971, 81.56)),  # 5
        (-18.761, 0.2, None),
        (25.828, 1.41, (1.55332, 71.68)),
        (1323.081, d8, None),
        (-65.082, 0.4, (1.85135, 40.1)),
        (7.926, 1.65, None),  # 10
        (-9.658, 0.4, (1.59282, 68.63)),
        (58.866, 0.2, None),
        (24.456, 1.3, (1.92286, 20.88)),
        (-33.938, d14, None),
        (INF, d15, None),  # 15: stop
        (6.078, 3.2, (1.58313, 59.38)),
        (-31.937, 0.2, None),
        (9.376, 2.31, (1.59551, 39.24)),
        (-5.557, 0.4, (1.91082, 35.25)),
        (4.348, 2.3, (1.497, 81.54)),  # 20
        (-13.641, d21, None),
        (17.973, 1.64, (1.69895, 30.13)),
        (-5.616, 0.4, (1.883, 40.76)),
        (5.645, d24, None),
        (353.417, 2.4, (1.4971, 81.56)),  # 25
        (-6.966, 2.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526116B2/example-12")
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
