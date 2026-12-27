"""US8320052B2/example-3: zoom lens, 12 elements, 14.18 to 41.19 mm, f/3.57 to 6.37. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d18, d21
    1: (14.18, 3.57, 29.33, 2.32, 5.0),
    2: (24.19, 4.7, 14.72, 2.27, 19.73),
    3: (41.19, 6.37, 1.14, 14.89, 20.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.617, -4.41375e-06, -1.89647e-07, 3.00676e-09, -2.64461e-11, 8.44972e-14),
    10: (-0.225, 4.7243e-05, 4.16369e-07, -9.11347e-10, 1.54017e-10, 0.0),
    17: (-2.601, -1.86279e-04, -1.12042e-06, -8.77066e-08, 6.52665e-10, 0.0),
    18: (9.155, -7.64848e-06, -1.76583e-07, -4.93629e-08, 7.06373e-10, 0.0),
    21: (0.0, 1.11691e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (343.458, 2.7, (1.7725, 49.6)),  # 1
        (22.253, 2.65, None),
        (56.701, 2.32, (1.58313, 59.38)),
        (12.937, 7.41, None),
        (26.735, 2.99, (1.84666, 23.78)),  # 5
        (55.317, d6, None),
        (55.298, 1.8, (1.883, 40.76)),
        (-76.372, 3.72, None),
        (INF, 1.89, None),  # 9: stop
        (13.655, 4.41, (1.497, 81.54)),  # 10
        (-25.749, 1.07, (1.91082, 35.25)),
        (24.162, 0.54, None),
        (32.987, 1.26, (1.5927, 35.31)),
        (16.457, 0.4, None),
        (9.944, 2.99, (1.51742, 52.43)),  # 15
        (18.029, 3.02, None),
        (23.4, 5.32, (1.497, 81.61)),
        (-70.906, d18, None),
        (715.284, 1.0, (1.834, 37.16)),
        (24.005, 0.8, (1.634, 22.88)),  # 20
        (56.715, d21, None),
        (-60.709, 4.6, (1.7859, 44.2)),
        (-31.188, 10.0, None),
        (INF, 4.8, (1.51633, 64.14)),
        (INF, 1.5, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8320052B2/example-3")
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
