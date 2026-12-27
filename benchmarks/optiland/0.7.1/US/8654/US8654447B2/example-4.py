"""US8654447B2/example-4: zoom lens, 11 elements, 5.09 to 24.38 mm, f/3.61 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d11, d14, d17, d20
    1: (5.09, 3.61, 0.6, 6.15, 11.15, 4.25, 1.37),
    2: (11.01, 4.17, 4.15, 2.59, 6.69, 6.61, 3.48),
    3: (24.38, 5.82, 6.24, 0.5, 1.37, 8.61, 6.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.17199e-04, 4.67326e-07, -4.83899e-09, -4.985e-10),
    6: (0.0, 8.62164e-05, 1.22948e-06, -4.70691e-08, 2.02796e-10),
    7: (0.0, 3.41203e-04, 2.11567e-05, -3.76402e-07, 0.0),
    8: (0.0, -6.99718e-04, 1.42343e-05, 3.65675e-06, 0.0),
    12: (0.0, -4.51883e-05, -1.49311e-04, 2.39204e-05, -1.5543e-06),
    13: (0.0, 7.59634e-05, -1.11311e-04, 1.63791e-05, -1.06863e-06),
    15: (0.0, -2.0739e-04, 3.99255e-06, -2.28648e-07, 5.67023e-09),
    20: (0.0, 6.22513e-04, 9.23295e-06, -1.97445e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d17, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (-196.178, 0.8, (2.00178, 19.32)),  # 1
        (15.848, 1.13, None),
        (INF, 8.4, (1.90366, 31.31)),
        (INF, 0.3, None),
        (11.321, 2.8, (1.8208, 42.71)),  # 5
        (-20.878, d6, None),
        (-14.827, 0.5, (1.864, 40.58)),
        (6.152, 1.02, None),
        (-22.296, 0.45, (1.883, 40.8)),
        (9.189, 1.15, (1.92286, 18.9)),  # 10
        (161.222, d11, None),
        (15.489, 1.1, (1.6779, 55.34)),
        (-18.884, 0.2, None),
        (INF, d14, None),  # 14: stop
        (11.647, 2.86, (1.62299, 58.12)),  # 15
        (-7.052, 0.54, (1.84666, 23.78)),
        (-12.334, d17, None),
        (-34.753, 0.5, (2.00069, 25.46)),
        (6.089, 2.25, (1.4971, 81.56)),
        (-248.863, d20, None),  # 20
        (98.752, 2.15, (2.0033, 28.27)),
        (-13.57, 3.43, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8654447B2/example-4")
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
