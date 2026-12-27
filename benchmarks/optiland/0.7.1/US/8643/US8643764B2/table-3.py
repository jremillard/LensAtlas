"""US8643764B2/table-3: zoom lens, 12 elements, 6.05 to 23.46 mm, f/1.85 to 2.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d20, d23
    1: (6.05, 1.85, 0.48, 19.49, 5.18, 5.44),
    2: (12.72, 2.18, 7.72, 6.24, 8.84, 7.37),
    3: (23.46, 2.59, 14.78, 1.19, 16.06, 7.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.22305e-04, -3.78786e-06, 1.6367e-08, -3.83663e-10),
    7: (0.0, 4.70833e-05, -3.49825e-06, -1.99464e-08, 2.89545e-10),
    11: (-0.862, 5.16574e-05, 1.85386e-07, 0.0, 0.0),
    12: (0.0, 9.42257e-05, 0.0, 0.0, 0.0),
    18: (0.0, 1.6225e-05, 1.1523e-07, 0.0, 0.0),
    21: (0.0, -5.48767e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d20, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (34.234, 1.0, (1.94595, 17.98)),  # 1
        (26.431, 3.4, (1.816, 46.62)),
        (304.697, d3, None),
        (58.742, 1.0, (1.883, 40.76)),
        (8.027, 4.28, None),  # 5
        (-37.316, 1.0, (1.6935, 53.21)),
        (27.854, 1.53, None),
        (25.275, 1.91, (1.92286, 20.88)),
        (-1287.866, d9, None),
        (INF, 0.5, None),  # 10: stop
        (14.062, 2.11, (1.85135, 40.1)),
        (-229.434, 0.17, None),
        (8.396, 2.43, (1.58913, 61.14)),
        (25.547, 0.7, (1.74077, 27.79)),
        (6.543, 1.66, None),  # 15
        (-45.415, 0.7, (1.76182, 26.52)),
        (13.788, 2.5, (1.58313, 59.38)),
        (-12.682, 0.5, None),
        (INF, 0.1, (1.51, 57)),
        (INF, d20, None),  # 20
        (14.086, 3.0, (1.7432, 49.34)),
        (-61.445, 0.8, (1.69895, 30.13)),
        (50.317, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8643764B2/table-3")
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
