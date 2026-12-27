"""US8564711B2/example-6: zoom lens, 11 elements, 4.59 to 105.77 mm, f/3.33 to 6.61. Optiland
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
    1: (4.59, 3.33, 44.02, 0.3, 19.68, 4.21, 2.27, 5.01),
    2: (9.55, 4.37, None, 6.31, 12.43, 6.03, 6.36, 4.6),
    3: (19.73, 5.29, None, 14.27, 7.8, 8.89, 7.64, 3.81),
    4: (45.12, 6.64, None, 21.51, 4.24, 11.99, 9.8, 3.0),
    5: (105.77, 6.61, None, 29.0, 1.2, 10.15, 11.84, 3.24),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 1.34e-08, -1.2e-07, 5.83e-08),
    10: (0.0, 5.17e-05, 6.68e-06, -3.99e-08),
    14: (0.0, -2.29e-04, 3.34e-06, -1.08e-07),
    15: (0.0, 3.32e-04, 5.81e-07, -6.1e-08),
    21: (0.0, 3.17e-05, 2.81e-12, 0.0),
    22: (0.0, 2.47e-04, 3.25e-07, -6.58e-08),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (50.685, 1.0, (1.91082, 35.25)),  # 1
        (27.784, 0.1, None),
        (28.551, 3.25, (1.497, 81.61)),
        (-139.32, 0.15, None),
        (22.304, 2.3, (1.497, 81.61)),  # 5
        (92.726, d6, None),
        (39.991, 0.4, (1.883, 40.76)),
        (6.211, 2.95, None),
        (-9.818, 0.4, (1.7432, 49.34)),
        (23.762, 0.3, None),  # 10
        (14.946, 1.53, (1.94595, 17.98)),
        (INF, d12, None),
        (INF, 0.0, None),  # 13: stop
        (7.032, 2.5, (1.58913, 61.25)),
        (-239.72, 0.8, None),  # 15
        (25.427, 0.4, (1.91082, 35.25)),
        (5.2, 2.8, (1.58313, 59.38)),
        (-11.329, d18, None),
        (-48.598, 0.6, (1.6223, 53.17)),
        (8.436, d20, None),  # 20
        (20.654, 2.6, (1.497, 81.61)),
        (-11.917, d22, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8564711B2/example-6")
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
