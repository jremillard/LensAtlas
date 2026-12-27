"""US9158099B2/example-3: zoom lens, 11 elements, 4.41 to 101.7 mm, f/3.2 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21
    1: (4.41, 3.2, 0.31, 15.6, 1.47, 4.45, 5.87),
    2: (20.82, 5.35, 11.93, 5.53, 6.12, 11.1, 4.06),
    3: (101.7, 6.9, 22.7, 0.54, 6.33, 16.51, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 4.01038e-04, -8.36025e-06, -4.92569e-07),
    9: (0.0, 2.35077e-04, -1.57539e-05, 0.0),
    13: (0.0, -4.86266e-04, 5.75719e-06, -1.27642e-06),
    14: (0.0, 4.56002e-04, 1.2963e-06, -1.18507e-06),
    20: (0.0, -2.91616e-04, 0.0, 0.0),
    21: (0.0, 1.80978e-04, -3.29481e-09, -1.02926e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (31.456, 0.7, (1.91082, 35.25)),  # 1
        (18.784, 2.56, (1.497, 81.54)),
        (INF, 0.15, None),
        (17.827, 2.11, (1.497, 81.54)),
        (83.811, d5, None),  # 5
        (200.0, 0.3, (1.83481, 42.71)),
        (5.069, 2.8, None),
        (-9.371, 0.4, (1.74156, 49.21)),
        (23.371, 0.1, None),
        (15.463, 1.25, (1.94595, 17.98)),  # 10
        (-50.853, d11, None),
        (INF, 0.66, None),  # 12: stop
        (6.841, 1.87, (1.58313, 59.38)),
        (-14.028, 1.55, None),
        (108.155, 0.4, (1.91082, 35.25)),  # 15
        (5.565, 2.01, (1.497, 81.54)),
        (-8.603, d17, None),
        (-23.868, 0.5, (1.5311, 55.91)),
        (10.707, d19, None),
        (5407.914, 1.9, (1.5311, 55.91)),  # 20
        (-8.677, d21, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9158099B2/example-3")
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
