"""US9304298B2/example-3: zoom lens, 9 elements, 3.82 to 18.35 mm, f/3.86 to 5.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d10, d11, d16, d18
    1: (3.82, 3.86, 45.215, 0.5, 9.39, 5.84, 2.4, 1.45),
    2: (8.37, 4.91, None, 4.0, 5.89, 1.93, 3.59, 4.17),
    3: (18.35, 5.49, None, 8.99, 0.9, 0.9, 4.2, 4.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.79432e-04, -4.29538e-07, 1.90394e-08, -4.62468e-10),
    6: (0.0, 1.467586e-04, 1.73874e-07, 0.0, 0.0),
    7: (0.0, -1.45072e-04, -4.84437e-05, -2.95716e-08, 4.62249e-08),
    8: (0.0, -1.78443e-03, 2.94906e-05, -1.40099e-05, 2.0305e-09),
    9: (0.0, -9.30675e-04, 7.17812e-05, 8.73913e-07, -2.09447e-07),
    10: (0.0, -1.09602e-03, 3.04657e-05, -1.22498e-07, 0.0),
    12: (0.0, -4.30124e-04, 2.72025e-06, 0.0, 0.0),
    13: (0.0, 6.524e-04, -3.16143e-06, 3.85219e-07, 0.0),
    19: (0.0, 1.58687e-04, 7.76641e-06, -1.05484e-07, 0.0),
    20: (0.0, 1.20347e-03, -4.02664e-06, 1.03124e-07, 0.0),
}  # fmt: skip


def rows(d6, d10, d11, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.5, (2.001, 29.13)),  # 1
        (9.68, 1.97, None),
        (INF, 8.1, (1.92286, 20.88)),
        (INF, 0.15, None),
        (11.43, 2.83, (1.61881, 63.85)),  # 5
        (-11.133, d6, None),
        (-24.279, 0.5, (1.8537, 40.58)),
        (4.179, 1.26, None),
        (14.302, 1.78, (2.103, 18.05)),
        (4710.816, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (6.409, 2.44, (1.61881, 63.85)),
        (-13.508, 2.39, None),
        (29.992, 0.4, (2.001, 29.13)),
        (4.349, 2.39, (1.48749, 70.23)),  # 15
        (-8.597, d16, None),
        (-20.612, 0.4, (1.7859, 44.2)),
        (7.299, d18, None),
        (11.03, 3.09, (1.53071, 55.69)),
        (-9.161, 2.0, None),  # 20
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.94, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9304298B2/example-3")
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
