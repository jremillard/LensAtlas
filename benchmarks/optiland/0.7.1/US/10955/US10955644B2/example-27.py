"""US10955644B2/example-27: zoom lens, 21 elements, 152.25 to 393.11 mm, f/4.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d22, d24
    1: (152.25, 4.58, 58.72, 52.89, 5.24, 22.95, 2.08),
    2: (244.93, 4.58, 84.9, 26.77, 6.8, 20.29, 3.12),
    3: (393.11, 4.58, 108.78, 2.63, 2.93, 24.71, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.62615e-06, 5.45187e-09, -1.06603e-11, 2.59025e-14),
    14: (0.0, 2.98721e-06, 6.43178e-09, -1.12044e-11, 2.95382e-14),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (145.227, 11.73, (1.48749, 70.23)),  # 1
        (2973.253, 0.2, None),
        (138.335, 3.0, (1.673, 38.26)),
        (75.845, 16.95, (1.43875, 94.66)),
        (985.334, d5, None),  # 5
        (-436.095, 3.94, (1.85478, 24.8)),
        (-74.917, 1.6, (1.48749, 70.23)),
        (49.184, 2.84, (1.8, 29.84)),
        (62.645, 5.78, None),
        (-71.98, 1.5, (1.83481, 42.71)),  # 10
        (194.121, d11, None),
        (INF, 1.8, None),  # 12: stop
        (70.532, 5.97, (1.497, 81.54)),
        (-111.78, 3.27, None),
        (-638.347, 1.5, (1.84666, 23.78)),  # 15
        (129.89, 6.64, (1.43875, 94.66)),
        (-65.692, 0.2, None),
        (82.485, 16.58, (1.43875, 94.66)),
        (-45.906, d19, None),
        (183.146, 1.1, (1.7725, 49.6)),  # 20
        (25.017, 2.5, (1.85478, 24.8)),
        (36.54, d22, None),
        (71.798, 1.0, (1.58144, 40.75)),
        (26.976, d24, None),
        (30.066, 3.13, (1.43875, 94.66)),  # 25
        (327.127, 1.89, None),
        (205.926, 2.45, (1.85478, 24.8)),
        (-49.304, 0.9, (1.59282, 68.63)),
        (37.671, 2.29, None),
        (-77.012, 0.9, (1.7725, 49.6)),  # 30
        (47.424, 3.19, None),
        (45.955, 5.4, (1.58313, 59.38)),
        (-91.431, 23.51, None),
        (37.861, 8.37, (1.65412, 39.68)),
        (-88.792, 1.3, (1.92286, 20.88)),  # 35
        (138.592, 35.09, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-27")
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
