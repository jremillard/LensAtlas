"""US8253845B2/example-8: zoom lens, 9 elements, 5.17 to 24.38 mm, f/3.89 to 5.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19
    1: (5.17, 3.89, 0.3, 9.267, 4.024, 2.76, 0.011548),
    2: (11.23, 4.64, 5.533, 3.112, 3.94, 5.49, 0.014359),
    3: (24.38, 5.96, 11.134, 0.684, 10.453, 3.379, 0.022289),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (-2.22073552, -3.64568136e-04, -4.56755836e-03, -4.21968912e-03, 1.0092337e-03, -2.0586232e-04, -2.94607675e-04, 9.25510785e-05, -1.25516741e-05),
    15: (-1.5332473, 7.5937469e-04, -2.79929469e-03, 1.34133859e-03, -3.94619875e-03, 1.57094848e-03, 3.72756223e-04, -5.79770243e-04, 1.62013671e-04),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (22.2687, 0.63, (1.94595, 17.98)),  # 1
        (14.9997, 2.26, (1.83481, 42.71)),
        (INF, d3, None),
        (266.4489, 0.54, (1.90366, 31.32)),
        (4.7142, 1.61, None),  # 5
        (INF, 0.51, (1.834, 37.16)),
        (9.7205, 0.1, None),
        (6.8886, 1.8, (1.94595, 17.98)),
        (35.7702, d9, None),
        (INF, 0.8, None),  # 10: stop
        (3.5163, 3.02, (1.58913, 61.14)),
        (-11.1646, 0.5, (1.92286, 18.9)),
        (INF, 0.2, None),
        (5.0713, 0.91, (1.80348, 40.44)),
        (3.2472, d15, None),  # 15
        (8.9999, 1.8, (1.62041, 60.29)),
        (35.1447, d17, None),
        (INF, 0.85, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8253845B2/example-8")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
