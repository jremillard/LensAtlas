"""US7502172B2/example-3: zoom lens, 7 elements, 6.5 to 18.6 mm, f/3.3 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.5, 3.3, 13.49, 2.42, 2.1),
    2: (10.9, 4.3, 6.24, 6.03, 1.62),
    3: (18.6, 6.0, 1.5, 11.55, 1.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.6012, 7.8726e-04, -5.6369e-06, -2.4476e-07, 3.2708e-09),
    2: (-2.4886, 6.9673e-04, 2.0024e-05, -1.0587e-06, 7.8232e-09),
    3: (-1.7671, 3.6415e-04, 4.0846e-05, -3.9529e-06, 0.0),
    11: (-3.9944, -2.6447e-04, -6.5077e-05, 1.3413e-06, 0.0),
    12: (-275.435, 1.3787e-03, -1.1378e-04, 2.8956e-07, 0.0),
    13: (0.0, -8.3229e-04, -1.4075e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-10.44, 0.92, (1.497, 81.54)),  # 1
        (65.67, d2, None),
        (5.64, 1.24, (1.8061, 40.92)),
        (-63.9, 0.1, None),
        (INF, 0.16, None),  # 5: stop
        (7.22, 1.59, (1.8044, 39.59)),
        (-11.06, 0.01, (1.56384, 60.67)),
        (-11.06, 0.6, (1.80518, 25.42)),
        (3.13, d9, None),
        (-21.26, 1.95, (1.52542, 55.78)),  # 10
        (-7.04, d11, None),
        (18.9, 0.81, (1.52542, 55.78)),
        (71.91, 0.51, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.54, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7502172B2/example-3")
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
