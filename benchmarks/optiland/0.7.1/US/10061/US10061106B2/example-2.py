"""US10061106B2/example-2: zoom lens, 17 elements, 12.36 to 98.01 mm, f/4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.36, 4.07, 0.64, 35.84, 2.44, 5.59),
    2: (34.63, 4.07, 24.35, 12.97, 10.16, 12.92),
    3: (98.01, 4.07, 53.29, 1.3, 19.66, 12.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -5.71018e-06, 8.04156e-08, -2.16056e-10, 2.98312e-13, 5e-17, 0.0),
    7: (0.0, -2.80152e-05, 3.52486e-08, -1.99144e-09, 5.01593e-11, -5.0769e-13, 1.99802e-15),
    14: (0.0, -7.30206e-06, -5.47006e-08, 8.97192e-11, -2.64931e-13, 0.0, 0.0),
    15: (0.0, 1.56126e-05, -7.2535e-08, 2.12984e-10, -7.4671e-13, 0.0, 0.0),
    23: (0.0, 1.04497e-05, 6.73868e-09, -3.08576e-11, 0.0, 0.0, 0.0),
    29: (0.0, 4.07614e-06, -7.27569e-08, 2.16624e-10, -5.77199e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (92.076, 2.5, (1.85478, 24.8)),  # 1
        (66.463, 7.23, (1.497, 81.54)),
        (INF, 0.15, None),
        (60.017, 5.04, (1.497, 81.54)),
        (165.389, d5, None),  # 5
        (150.938, 1.65, (1.88227, 37.18)),
        (13.667, 7.35, None),
        (-21.491, 1.0, (1.59282, 68.62)),
        (31.144, 4.13, (2.00069, 25.46)),
        (-42.582, 1.17, None),  # 10
        (-22.083, 1.2, (1.83481, 42.73)),
        (-49.886, d12, None),
        (INF, 1.5, None),  # 13: stop
        (23.726, 4.23, (1.58253, 59.32)),
        (-416.167, 4.15, None),  # 15
        (52.017, 3.48, (1.497, 81.54)),
        (-52.017, 0.5, None),
        (66.0, 1.0, (1.91082, 35.25)),
        (15.75, 3.81, (1.497, 81.54)),
        (62.829, 1.2, None),  # 20
        (23.802, 0.8, (1.85478, 24.8)),
        (17.322, 5.17, (1.58253, 59.32)),
        (-56.874, d23, None),
        (154.658, 0.9, (1.83481, 42.73)),
        (11.055, 3.48, (1.80809, 22.76)),  # 25
        (17.5, d26, None),
        (30.0, 1.2, (2.001, 29.13)),
        (20.354, 10.0, (1.51593, 64.25)),
        (-31.081, 11.35, None),
        (INF, 4.0, (1.51633, 64.14)),  # 30
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10061106B2/example-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
