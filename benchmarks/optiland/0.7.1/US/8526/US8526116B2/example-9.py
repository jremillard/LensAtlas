"""US8526116B2/example-9: zoom lens, 14 elements, 5 to 48.02 mm, f/3.98 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d14, d15, d23, d26
    1: (5.0, 3.98, 0.5, 13.89, 5.98, 7.79, 1.41),
    2: (14.53, 5.82, 7.11, 7.28, 2.21, 9.48, 3.48),
    3: (48.02, 6.81, 13.62, 0.78, 0.93, 2.94, 11.31),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -5.10488e-05, -2.00093e-07, 1.93559e-09),
    6: (0.0, 1.13214e-06, -2.28173e-07, 1.02834e-09),
    9: (0.0, -4.28804e-04, -9.29076e-06, 5.13867e-07),
    10: (0.0, -1.38831e-03, -4.732e-05, -4.07096e-06),
    16: (0.0, -5.66901e-05, -4.99021e-06, 2.53365e-07),
    17: (0.0, 9.78066e-07, -9.59051e-06, 2.306e-07),
    23: (0.0, 6.33623e-04, 1.47846e-05, 1.1088e-06),
    27: (0.0, -9.1788e-04, 9.84765e-05, -3.80817e-06),
    28: (0.0, -3.73708e-04, 9.66563e-05, -4.09629e-06),
}  # fmt: skip


def rows(d8, d14, d15, d23, d26):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (-42.638, 0.6, (1.91082, 35.25)),  # 1
        (23.736, 1.4, None),
        (INF, 12.5, (1.90366, 31.32)),
        (INF, 0.2, None),
        (38.203, 2.57, (1.4971, 81.56)),  # 5
        (-16.866, 0.2, None),
        (12.908, 2.21, (1.497, 81.61)),
        (-1558.552, d8, None),
        (47.442, 0.45, (1.8061, 40.88)),
        (4.181, 2.61, None),  # 10
        (-8.399, 0.4, (1.7725, 49.6)),
        (-21.851, 0.2, None),
        (20.463, 1.29, (1.92286, 20.88)),
        (-30.822, d14, None),
        (INF, d15, None),  # 15: stop
        (6.74, 2.05, (1.58313, 59.38)),
        (30.234, 0.2, None),
        (10.498, 2.24, (1.53172, 48.84)),
        (-7.277, 0.4, (1.762, 40.1)),
        (65.229, 0.91, None),  # 20
        (19.523, 0.4, (1.91082, 35.25)),
        (5.069, 2.49, (1.4971, 81.56)),
        (-12.738, d23, None),
        (-17.039, 1.01, (1.59551, 39.24)),
        (-8.122, 0.4, (1.883, 40.76)),  # 25
        (40.52, d26, None),
        (27.007, 2.08, (1.53071, 55.69)),
        (-14.348, 0.6, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),  # 30
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8526116B2/example-9")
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
