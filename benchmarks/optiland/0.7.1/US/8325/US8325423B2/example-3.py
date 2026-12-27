"""US8325423B2/example-3: zoom lens, 11 elements, 6.06 to 18.79 mm, f/1.88 to 2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.06, 1.88, 0.73, 20.29, 5.89, 3.5),
    2: (12.73, 2.24, 8.38, 6.35, 9.55, 5.48),
    3: (23.49, 2.7, 16.98, 1.47, 16.2, 5.0),
    4: (8.18, 2.0, 3.59, 13.32, 6.82, 4.42),
    5: (18.79, 2.52, 12.88, 2.16, 13.36, 6.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.83861e-04, -4.87899e-06, 5.56765e-08, -4.48996e-10),
    7: (0.0, 8.73933e-05, -5.31729e-06, 3.79977e-08, -2.41882e-10),
    11: (0.0, 2.0687e-05, 1.0676e-07, 0.0, 0.0),
    12: (0.0, 1.05879e-04, 0.0, 0.0, 0.0),
    19: (0.0, 2.54312e-05, 2.25398e-08, 0.0, 0.0),
    20: (0.0, -2.05812e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (37.516, 1.0, (1.94595, 17.98)),  # 1
        (28.269, 3.65, (1.816, 46.62)),
        (308.051, d3, None),
        (85.041, 1.0, (1.883, 40.76)),
        (8.923, 4.16, None),  # 5
        (-199.432, 1.0, (1.59201, 67.02)),
        (14.964, 2.3, None),
        (20.381, 2.02, (1.92286, 20.88)),
        (76.402, d9, None),
        (INF, 0.5, None),  # 10: stop
        (13.68, 2.11, (1.85135, 40.1)),
        (-448.191, 0.0, None),
        (INF, 0.1, None),
        (8.472, 2.34, (1.6516, 58.55)),
        (25.86, 0.7, (1.74077, 27.79)),  # 15
        (6.299, 1.87, None),
        (-39.809, 0.7, (1.78472, 25.68)),
        (15.491, 2.6, (1.58313, 59.38)),
        (-12.041, d19, None),
        (11.431, 2.8, (1.497, 81.54)),  # 20
        (83.333, d21, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.02, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8325423B2/example-3")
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
