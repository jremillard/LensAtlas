"""US8564711B2/example-2: zoom lens, 11 elements, 4.55 to 104.69 mm, f/3.03 to 7.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d20, d22
    1: (4.55, 3.03, 44.375, 0.31, 21.21, 1.8, 1.9, 7.92),
    2: (9.56, 3.8, None, 6.27, 12.12, 5.93, 2.49, 7.42),
    3: (21.3, 5.02, None, 13.74, 7.48, 11.13, 4.87, 5.51),
    4: (49.9, 6.99, None, 20.0, 4.5, 14.91, 9.75, 3.1),
    5: (104.69, 7.12, None, 26.15, 1.35, 12.93, 12.61, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, 1.34e-04, -2.22e-06, -8.39e-07, -9.98e-09, 8.07e-10),
    10: (0.0, -7.32e-05, -8.6e-06, -2.88e-07, -8.78e-09, 5.81e-10),
    14: (0.0, -2.03e-04, 5.17e-06, -1.61e-06, 1.7e-07, -3.9e-09),
    15: (0.0, 2.3e-04, 1.22e-05, -2.57e-06, 3.54e-07, -1.08e-08),
    18: (0.0, 8.88e-05, 5.46e-06, -7.67e-07, -1.14e-07, 7.11e-09),
    19: (0.0, 4.87e-05, 2.87e-05, -5.35e-07, -2.15e-07, 1.77e-08),
    20: (0.0, 1.67e-04, 8.83e-06, 1.85e-06, -1.45e-07, -1.78e-09),
    21: (0.0, 1.19e-04, -1.42e-05, 1.5e-06, -7.71e-08, 1.54e-09),
    22: (0.0, 2.34e-04, -2e-05, 1.71e-06, -8.32e-08, 1.65e-09),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (33.931, 0.9, (1.834, 37.16)),  # 1
        (20.223, 0.1, None),
        (20.002, 3.65, (1.497, 81.54)),
        (332.406, 0.1, None),
        (24.19, 2.41, (1.497, 81.54)),  # 5
        (180.53, d6, None),
        (142.18, 0.45, (1.883, 40.76)),
        (5.638, 3.27, None),
        (-10.443, 0.4, (1.77377, 47.17)),
        (-1896.873, 0.17, None),  # 10
        (40.83, 1.47, (1.94595, 17.98)),
        (-26.621, d12, None),
        (INF, 0.0, None),  # 13: stop
        (6.051, 2.36, (1.58313, 59.38)),
        (-260.21, 1.09, None),  # 15
        (15.169, 0.53, (1.91082, 35.25)),
        (3.916, 2.41, (1.58313, 59.38)),
        (-57.176, d18, None),
        (-32.754, 0.4, (1.5311, 55.91)),
        (10.593, d20, None),  # 20
        (16.011, 2.37, (1.497, 81.54)),
        (-14.463, d22, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8564711B2/example-2")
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
