"""US8879162B2/example-11: zoom lens, 5 elements, 5.06 to 19.43 mm, f/3.26 to 6.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10
    1: (5.06, 3.26, 13.01, 8.67),
    2: (9.66, 4.33, 5.02, 12.6),
    3: (19.43, 6.62, 0.6, 20.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.44295e-04, 2.15075e-05, -8.11541e-07, 1.34394e-08),
    2: (-0.373, -1.65892e-03, 2.11303e-05, -6.30975e-06, 0.0),
    3: (0.0, -1e-03, 0.0, 0.0, 0.0),
    4: (0.0, -8.15805e-04, -6.33765e-05, 1.00141e-05, -4.42234e-07),
    6: (-0.474, 1.26124e-03, -6.39958e-05, 8.12203e-06, 0.0),
    7: (0.0, 2.8992e-03, 2.12036e-04, -4.21957e-05, 0.0),
    8: (0.0, 3.99596e-03, 4.04408e-04, -5.52953e-05, 0.0),
    10: (0.0, 6.79577e-03, 4.57237e-04, 7.73831e-05, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-39.579, 0.1, (1.53071, 55.69)),  # 1
        (3.414, 1.5, None),
        (6.244, 1.78, (1.63493, 23.9)),
        (14.0, d4, None),
        (INF, 0.0, None),  # 5: stop
        (3.382, 1.72, (1.497, 81.54)),
        (-10.093, 0.1, None),
        (-9.747, 1.0, (1.68893, 31.07)),
        (-15.326, 0.8, (1.68893, 31.07)),
        (35.352, d10, None),  # 10
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8879162B2/example-11")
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
