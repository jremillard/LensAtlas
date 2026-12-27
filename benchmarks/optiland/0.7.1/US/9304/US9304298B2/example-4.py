"""US9304298B2/example-4: zoom lens, 9 elements, 3.82 to 18.35 mm, f/3.95 to 5.57. Optiland 0.7.1.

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
    1: (3.82, 3.95, 45.085, 0.5, 9.69, 5.23, 2.36, 0.98),
    2: (8.37, 5.09, None, 4.33, 5.86, 1.75, 3.76, 3.06),
    3: (18.35, 5.57, None, 9.29, 0.9, 0.9, 3.95, 3.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.50197e-04, -8.51991e-07, 1.09609e-08, -3.86917e-10),
    6: (0.0, 1.98782e-04, -4.19557e-07, 0.0, 0.0),
    7: (0.0, -1.8387e-03, 9.71472e-05, -7.12997e-06, 2.11448e-07),
    8: (0.0, -3.2137e-03, 3.1112e-05, -1.24058e-05, -1.65452e-08),
    9: (0.0, -7.98548e-04, 6.00564e-06, 3.50746e-07, -7.7067e-08),
    10: (0.0, -1.26595e-03, 9.71283e-08, -9.28803e-09, 0.0),
    12: (0.0, -3.65084e-04, 4.50026e-06, 0.0, 0.0),
    13: (0.0, 8.45812e-04, -2.79446e-06, 5.9594e-07, 0.0),
    19: (0.0, 8.47209e-04, -2.16855e-05, -1.2099e-07, 0.0),
    20: (0.0, 2.82969e-03, -6.1124e-05, 1.16675e-07, 0.0),
}  # fmt: skip


def rows(d6, d10, d11, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.5, (2.001, 29.13)),  # 1
        (9.311, 2.03, None),
        (INF, 8.1, (1.92286, 20.88)),
        (INF, 0.15, None),
        (11.656, 2.85, (1.61881, 63.85)),  # 5
        (-10.536, d6, None),
        (-31.34, 0.5, (1.85075, 40.16)),
        (4.033, 1.25, None),
        (15.621, 1.14, (2.103, 18.05)),
        (-299.752, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (6.392, 3.09, (1.61881, 63.85)),
        (-12.55, 2.31, None),
        (64.852, 0.4, (2.001, 29.13)),
        (4.55, 3.43, (1.48749, 70.23)),  # 15
        (-7.461, d16, None),
        (-12.468, 0.4, (1.7859, 44.2)),
        (8.86, d18, None),
        (10.575, 3.0, (1.53071, 55.69)),
        (-8.065, 1.98, None),  # 20
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.92, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9304298B2/example-4")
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
