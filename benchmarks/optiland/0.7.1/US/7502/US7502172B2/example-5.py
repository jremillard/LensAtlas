"""US7502172B2/example-5: zoom lens, 7 elements, 6.6 to 18.6 mm, f/3.3 to 6. Optiland 0.7.1.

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
    1: (6.6, 3.3, 13.06, 2.77, 2.49),
    2: (10.9, 4.3, 6.49, 6.6, 2.36),
    3: (18.6, 6.0, 2.09, 12.69, 2.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.2713, 4.6281e-04, 7.966e-06, -5.0117e-07, 1.1488e-08),
    2: (-14.3023, 4.3131e-04, 2.0709e-05, -1.5374e-06, 2.6027e-08),
    3: (-2.293, 8.4979e-04, -6.242e-05, 6.2228e-06, 0.0),
    11: (-13.6395, -7.9925e-04, -2.1441e-05, 1.4054e-06, -2.0937e-08),
    13: (2.6268, 1.1029e-03, 8.6287e-05, -2.4783e-06, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-16.49, 0.9, (1.497, 81.54)),  # 1
        (17.47, d2, None),
        (5.89, 1.31, (1.8061, 40.92)),
        (-48.57, 0.1, None),
        (INF, 0.38, None),  # 5: stop
        (7.66, 1.47, (1.8061, 40.92)),
        (-12.35, 0.01, (1.56384, 60.67)),
        (-12.35, 0.6, (1.80518, 25.42)),
        (3.3, d9, None),
        (40.76, 2.22, (1.52542, 55.78)),  # 10
        (-10.8, d11, None),
        (-34.89, 0.9, (1.52542, 55.78)),
        (-11.57, 0.25, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.23, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7502172B2/example-5")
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
