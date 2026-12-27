"""US10061106B2/example-8: zoom lens, 17 elements, 12.36 to 98 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.36, 4.08, 0.63, 36.14, 2.51, 5.52),
    2: (34.63, 4.09, 22.06, 11.89, 11.14, 12.24),
    3: (98.0, 4.08, 53.63, 1.3, 19.27, 12.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -7.61514e-06, 1.72618e-07, -7.7314e-10, 1.40082e-12, 0.0, 0.0),
    7: (0.0, -3.27699e-05, 1.47073e-07, -2.57495e-09, 6.0598e-11, -5.97956e-13, 1.88456e-15),
    14: (0.0, -7.00824e-06, -1.8054e-08, -1.23124e-10, 4.63732e-13, 0.0, 0.0),
    15: (0.0, 1.8838e-05, -3.00983e-08, -3.56964e-11, 0.0, 0.0, 0.0),
    23: (0.0, 9.95603e-06, -8.71075e-09, 2.57174e-10, -1.23011e-12, 0.0, 0.0),
    29: (0.0, 1.0089e-06, -6.12315e-08, 1.92293e-10, -6.86329e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (94.644, 2.5, (1.85478, 24.8)),  # 1
        (68.036, 7.05, (1.497, 81.54)),
        (INF, 0.15, None),
        (60.062, 5.1, (1.497, 81.54)),
        (173.633, d5, None),  # 5
        (202.797, 1.65, (1.88202, 37.22)),
        (14.079, 7.4, None),
        (-20.58, 1.0, (1.59282, 68.62)),
        (34.497, 4.23, (2.00069, 25.46)),
        (-39.61, 1.41, None),  # 10
        (-19.623, 1.2, (1.83481, 42.73)),
        (-37.436, d12, None),
        (INF, 1.5, None),  # 13: stop
        (23.558, 4.21, (1.58313, 59.38)),
        (-297.671, 4.1, None),  # 15
        (55.026, 3.62, (1.497, 81.54)),
        (-45.245, 0.5, None),
        (64.615, 1.0, (1.91082, 35.25)),
        (15.638, 3.58, (1.497, 81.54)),
        (45.0, 1.2, None),  # 20
        (23.579, 0.8, (1.85478, 24.8)),
        (17.001, 5.3, (1.58313, 59.38)),
        (-55.002, d23, None),
        (135.353, 0.9, (1.83481, 42.73)),
        (11.0, 3.15, (1.80809, 22.76)),  # 25
        (17.566, d26, None),
        (30.0, 1.2, (2.001, 29.13)),
        (20.204, 9.95, (1.51633, 64.14)),
        (-31.36, 11.12, None),
        (INF, 4.0, (1.51633, 64.14)),  # 30
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10061106B2/example-8")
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
