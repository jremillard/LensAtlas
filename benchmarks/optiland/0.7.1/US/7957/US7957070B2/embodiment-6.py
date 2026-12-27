"""US7957070B2/embodiment-6: zoom lens, 6 elements, 5.1 to 21.93 mm, f/2.59 to 5.96. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (5.1, 2.59, 16.63, 4.6, 2.999),
    2: (10.58, 3.64, 5.672, 10.211, 3.109),
    3: (21.93, 5.96, 0.88, 22.308, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20.0, -5.77098e-04, 2.16778e-05, -3.67842e-07, 2.26605e-09),
    2: (-0.630061, -3.61688e-04, -4.54523e-06, 9.54388e-07, -1.9289e-08),
    3: (0.582719, 1.81106e-04, -1.66087e-05, 6.07038e-07, -7.79703e-09),
    6: (0.742552, -1.46402e-03, -7.77951e-05, -1.38619e-06, -1.22583e-06),
    7: (-18.9121, -3.24238e-04, -5.71526e-05, -6.62005e-06, -4.42598e-07),
    10: (0.0, 2.0465e-04, 8.23001e-05, 0.0, 0.0),
    12: (4.10525, 7.18035e-04, -2.0675e-05, 7.96198e-07, -1.05179e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (214.861, 0.856, (1.83441, 37.285)),  # 1
        (6.216, 1.44, None),
        (11.506, 1.676, (2.00178, 19.3)),
        (27.509, d4, None),
        (INF, 0.0, None),  # 5: stop
        (6.066, 1.599, (1.6935, 53.201)),
        (-18.57, 0.1, None),
        (20.914, 1.508, (1.8484, 42.337)),
        (-5.878, 0.4, (1.68893, 31.161)),
        (4.322, d10, None),  # 10
        (38.25, 1.614, (1.58313, 59.461)),
        (-14.779, d12, None),
        (INF, 0.3, (1.5168, 64.198)),
        (INF, 0.72, None),
        (INF, 0.5, (1.56883, 56.044)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7957070B2/embodiment-6")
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
