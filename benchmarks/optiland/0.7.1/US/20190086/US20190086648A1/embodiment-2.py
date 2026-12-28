"""US20190086648A1/embodiment-2: wide-angle lens, 16 elements, 11.475 mm, f/4.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 11.475 / 4.01

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    8: (-1.16357, 0.0, 0.0, 0.0, 0.0),
    9: (2.91586, -6.96482e-05, 1.07311e-06, -5.11962e-09, 5.49903e-12),
    10: (0.055, -5.63447e-05, 1.17687e-06, -6.04906e-09, -3.52658e-11),
    20: (2.76265, -2.69072e-05, 2.03146e-07, -2.62322e-09, 7.12078e-12),
    21: (-2.67095, -5.35187e-05, 2.89171e-07, -9.97322e-10, -4.96553e-12),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.085, 4.5, (1.5168, 64.2)),  # 1
    (35.751, 1.98, None),
    (37.644, 4.0, (1.84666, 23.78)),
    (25.4, 10.31, None),
    (50.872, 4.5, (1.5168, 64.2)),  # 5
    (21.453, 1.08, None),
    (22.8, 3.0, (1.689, 52.8)),
    (10.381, 15.15, None),
    (38.762, 3.0, (1.689, 52.8)),
    (22.614, 4.51, None),  # 10
    (22.404, 5.0, (1.5927, 35.45)),
    (-10.328, 1.5, (1.7725, 49.62)),
    (23.944, 3.4, (1.71736, 29.5)),
    (-124.212, 2.0, None),
    (INF, 4.13851, None),  # 15: stop
    (54.249, 1.5, (1.90366, 31.31)),
    (11.817, 5.3, (1.71736, 29.5)),
    (-12.523, 1.5, (1.90366, 31.31)),
    (INF, 0.1, None),
    (31.365, 5.9, (1.689, 52.8)),  # 20
    (-14.263, 0.18, None),
    (-43.893, 1.6, (1.90366, 31.31)),
    (26.242, 5.4, (1.43875, 94.96)),
    (-235.496, 0.1, None),
    (53.239, 1.6, (1.90366, 31.31)),  # 25
    (24.371, 10.6, (1.4565, 90.27)),
    (-20.31, 38.01266, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 0.5035, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20190086648A1/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
