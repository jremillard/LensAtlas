"""US8218244B2/embodiment-2: zoom lens, 8 elements, 4.5 to 12.5 mm, f/2.8 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d15, d17
    1: (4.5, 2.8, 9.08, 1.24, 5.3029),
    2: (7.7, 4.1, 4.91, 8.49, 2.0403),
    3: (12.5, 5.5, 0.45, 13.4, 1.3301),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    3: (-7.19, -0.000129, -3.15e-05, 6.15e-06, -3.67e-07, 4.91e-09, 4.77e-10, -1.72e-11),
    4: (8.66, -0.000502, -4e-05, 7.91e-06, -2.94e-07, -4.58e-08, 4.78e-09, -1.35e-10),
    8: (-0.27, -0.000905, 5.76e-05, -2.46e-06, -1.27e-06, 2.5e-07, 1.29e-07, -2.62e-08),
    9: (-3.56, -0.000264, 0.000136, 5.27e-06, -8.35e-06, 1.26e-06, 5e-08, -2.74e-08),
    10: (0.0, 0.00092, 0.000132, 3.25e-06, 1.18e-06, -5.03e-07, -7.53e-09, 0.0),
    11: (0.0, 0.00197, 7.11e-05, 2.84e-05, 5.72e-07, -8e-07, -9.9e-09, 0.0),
    14: (0.0, -9.95e-05, -0.000165, -4.06e-05, -4.45e-06, 0.0, 0.0, 0.0),
    15: (0.0, 0.000332, -0.000142, -4.34e-05, -3.77e-06, 0.0, 0.0, 0.0),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (30.65, 0.56, (1.83, 42.7)),  # 1
        (6.2, 1.84, None),
        (-35.06, 6.0, (1.53, 56)),
        (16.97, 0.52, None),
        (24.01, 0.9, (1.85, 23.8)),  # 5
        (-59.45, d6, None),
        (INF, 0.15, None),  # 7: stop
        (6, 1.0, (1.53, 56)),
        (897.51, 0.07, None),
        (4.29, 1.73, (1.53, 56)),  # 10
        (20.47, 0.23, None),
        (6.01, 0.53, (1.92, 18.9)),
        (2.89, 0.64, None),
        (9.22, 0.7, (1.53, 56)),
        (9.08, d15, None),  # 15
        (-81.85, 1.58, (1.53, 56)),
        (-7.9, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8218244B2/embodiment-2")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
