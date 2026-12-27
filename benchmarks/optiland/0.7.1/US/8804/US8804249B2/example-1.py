"""US8804249B2/example-1: zoom lens, 11 elements, 4.79 to 23 mm, f/1.85 to 2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d18, d20
    1: (4.79, 1.85, 0.3, 19.38, 3.4, 5.03),
    2: (10.0, 2.22, 5.14, 7.81, 4.69, 7.48),
    3: (23.0, 2.83, 12.79, 1.8, 9.73, 8.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -5.35819e-05, 1.60135e-06, -3.41455e-08, 0.0, 0.0),
    8: (0.0, -1.10676e-04, 1.2824e-06, -5.21188e-08, 0.0, 0.0),
    12: (0.0, -1.02456e-04, -2.69926e-06, 1.12185e-07, -5e-09, -1e-10),
    13: (0.0, 1.05785e-04, -1.68222e-06, 9.33808e-08, -8.24415e-09, 0.0),
    18: (0.0, -2.39779e-05, -1.15333e-06, 4.59298e-07, 0.0, 0.0),
    19: (0.0, -1.18432e-04, 2.82205e-07, 9.00876e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d18, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (23.767, 0.6, (1.94595, 17.98)),  # 1
        (18.379, 0.01, (1.56384, 60.67)),
        (18.379, 2.79, (1.804, 46.58)),
        (162.345, d4, None),
        (86.97, 0.4, (1.91082, 35.25)),  # 5
        (6.745, 3.73, None),
        (-27.629, 0.4, (1.8061, 40.88)),
        (23.484, 0.49, None),
        (19.296, 1.8, (1.94595, 17.98)),
        (-82.786, d10, None),  # 10
        (INF, 0.1, None),  # 11: stop
        (8.464, 2.06, (1.7432, 49.29)),
        (366.703, 0.89, None),
        (10.086, 1.84, (1.7432, 49.34)),
        (103.649, 0.4, (1.8081, 22.76)),  # 15
        (5.864, 1.02, None),
        (40.235, 1.09, (1.497, 81.54)),
        (-23.177, d18, None),
        (10.855, 1.45, (1.53071, 55.69)),
        (47.619, d20, None),  # 20
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-1")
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
