"""US8994842B2/example-1: zoom lens, 8 elements, 14.27 to 41.17 mm, f/3.7 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d12, d14
    1: (14.27, 3.7, 27.79, 1.95, 8.59),
    2: (24.9, 4.6, 11.65, 6.02, 15.21),
    3: (41.17, 5.8, 3.2, 10.88, 25.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (55.206, 3.61587e-05, -4.90569e-07, 5.56253e-09, -2.97659e-11),
    4: (-0.639, 2.53915e-05, -3.8722e-07, 2.80346e-09, -1.81533e-11),
    8: (0.0, -2.82063e-05, -2.06359e-07, 7.86736e-09, -1.77341e-10),
    9: (0.0, 4.86449e-05, -2.4322e-07, 7.79158e-09, -1.74694e-10),
    13: (10.752, -4.8953e-05, 1.95403e-06, -3.3907e-08, 5.00099e-10),
    14: (3.686, -7.81833e-05, 1.74053e-06, -3.92602e-08, 5.00369e-10),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (68.66, 1.8, (1.788, 47.37)),  # 1
        (12.332, 4.02, None),
        (80.0, 2.01, (1.52542, 55.78)),
        (19.284, 2.79, None),
        (21.15, 2.88, (1.84666, 23.78)),  # 5
        (47.921, d6, None),
        (INF, 1.0, None),  # 7: stop
        (14.567, 3.04, (1.58209, 59.46)),
        (-35.255, 4.34, None),
        (-98.206, 1.78, (1.801, 34.97)),  # 10
        (10.111, 4.23, (1.48749, 70.23)),
        (-15.756, d12, None),
        (104.244, 1.78, (1.53071, 55.69)),
        (22.112, d14, None),
        (-46.801, 1.76, (1.80518, 25.42)),  # 15
        (-29.294, 14.01, None),
        (INF, 3.5, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8994842B2/example-1")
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
