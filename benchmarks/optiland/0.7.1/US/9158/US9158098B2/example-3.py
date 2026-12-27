"""US9158098B2/example-3: zoom lens, 11 elements, 4.55 to 174.87 mm, f/3.88 to 6.88. Optiland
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
    1: (4.55, 3.88, 42.5, 0.48, 17.31, 1.47, 2.42, 8.34),
    2: (28.21, 5.0, None, 19.34, 7.16, 9.32, 9.0, 4.49),
    3: (174.87, 6.88, None, 28.61, 0.5, 5.42, 30.1, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 6.34015e-04, 2.18875e-05, -3.31401e-06, 1.17218e-07),
    10: (0.0, 5.72573e-04, 6.94117e-07, -2.13581e-06, 8.95311e-08),
    14: (0.0, -3.39715e-04, 5.64902e-06, -4.89183e-07, 2.47289e-09),
    15: (0.0, 1.97393e-04, 9.3721e-06, -7.55161e-07, 1.29566e-08),
    21: (0.0, -6.8352e-04, -3.97071e-06, 1.65522e-06, -7.97399e-08),
    22: (0.0, -2.86777e-04, 4.09813e-06, 8.99804e-07, -4.54312e-08),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (42.672, 1.0, (1.91082, 35.25)),  # 1
        (24.799, 0.13, None),
        (24.64, 4.65, (1.497, 81.54)),
        (-251.69, 0.15, None),
        (24.626, 3.6, (1.497, 81.54)),  # 5
        (169.568, d6, None),
        (-133.765, 0.4, (1.883, 40.76)),
        (6.757, 2.27, None),
        (-8.308, 0.45, (1.74156, 49.21)),
        (25.509, 0.48, None),  # 10
        (19.169, 1.48, (1.94595, 17.98)),
        (-40.121, d12, None),
        (INF, 0.66, None),  # 13: stop
        (6.549, 2.76, (1.58313, 59.46)),
        (-38.493, 0.58, None),  # 15
        (23.27, 1.05, (1.91082, 35.25)),
        (4.859, 2.68, (1.48749, 70.23)),
        (-14.732, d18, None),
        (36.768, 0.62, (1.51633, 64.14)),
        (10.07, d20, None),  # 20
        (-35.811, 2.2, (1.4971, 81.56)),
        (-8.092, d22, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9158098B2/example-3")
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
