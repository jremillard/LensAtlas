"""US10955644B2/example-29: zoom lens, 21 elements, 103.33 to 397.4 mm, f/4.55 to 5.8. Optiland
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

POSITIONS = {  # focal length, F-number, d6, d11, d19, d26, d29, d32
    1: (103.33, 4.55, 6.0, 84.52, 2.8, 4.78, 15.24, 16.05),
    2: (202.61, 5.07, 50.31, 39.73, 3.29, 8.83, 11.5, 15.74),
    3: (397.4, 5.8, 88.25, 1.5, 3.57, 3.16, 14.26, 18.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -9.07612e-07, -6.61273e-10, -2.55292e-13),
    25: (0.0, -1.48006e-05, -7.22545e-09, 4.32608e-12),
}  # fmt: skip


def rows(d6, d11, d19, d26, d29, d32):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (220.886, 3.0, (1.48749, 70.23)),  # 1
        (88.93, 10.5, (1.497, 81.54)),
        (-489.374, 0.2, None),
        (106.945, 2.6, (1.801, 34.97)),
        (74.65, 10.5, (1.43875, 94.66)),  # 5
        (489.383, d6, None),
        (-453.239, 2.2, (1.497, 81.54)),
        (36.19, 5.0, (1.85478, 24.8)),
        (50.659, 3.61, None),
        (-108.632, 1.8, (1.72916, 54.68)),  # 10
        (245.978, d11, None),
        (42.751, 7.0, (1.6935, 53.21)),
        (183.936, 0.5, None),
        (35.153, 7.0, (1.497, 81.54)),
        (477.974, 2.0, None),  # 15
        (INF, 1.75, None),  # 16: stop
        (97.374, 1.6, (1.91082, 35.25)),
        (20.389, 9.0, (1.497, 81.54)),
        (-539.804, d19, None),
        (306.347, 3.8, (1.801, 34.97)),  # 20
        (-43.927, 1.2, (1.713, 53.87)),
        (87.301, 1.52, None),
        (-148.141, 1.2, (1.6968, 55.53)),
        (61.246, 3.5, None),
        (24.17, 5.79, (1.497, 81.54)),  # 25
        (-61.526, d26, None),
        (52.552, 1.2, (1.7725, 49.6)),
        (16.773, 2.26, (1.71736, 29.52)),
        (22.03, d29, None),
        (-49.651, 1.2, (1.7725, 49.6)),  # 30
        (21.519, 2.3, (1.80518, 25.42)),
        (74.674, d32, None),
        (108.115, 6.0, (1.62004, 36.26)),
        (-24.113, 0.2, None),
        (-24.157, 1.8, (1.94595, 17.98)),  # 35
        (-38.17, 44.57, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-29")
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
