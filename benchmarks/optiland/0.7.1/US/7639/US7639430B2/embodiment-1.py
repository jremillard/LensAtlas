"""US7639430B2/embodiment-1: zoom lens, 16 elements, 16.48 to 33.95 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d22, d30
    1: (16.48, 2.9, 24.19, 0.8, 11.03, 39.7908),
    2: (25.6, 2.9, 8.31, 7.19, 4.63, 49.9044),
    3: (33.95, 2.9, 1.82, 11.63, 0.2, 60.023),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    1: (0.0, 1.308623e-05, -1.712362e-08, 2.283492e-11, -1.937373e-14, 7.463068e-18),
    4: (0.0, 1.038522e-05, -4.243209e-09, -3.649043e-11, 4.578133e-14, 0.0),
    30: (0.0, 1.048439e-05, 1.548601e-08, 2.614619e-11, 0.0, 0.0),
}


def rows(d8, d15, d22, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (125.694, 2.0, (1.7725, 49.6)),  # 1
        (22.323, 8.46, None),
        (83.965, 1.8, (1.6935, 53.2)),
        (45.445, 4.95, None),
        (-185.919, 1.2, (1.7725, 49.6)),  # 5
        (45.233, 2.67, None),
        (41.692, 3.49, (1.84666, 23.9)),
        (133.102, d8, None),
        (65.389, 1.3, (1.80518, 25.4)),
        (24.732, 7.0, (1.54072, 47.2)),  # 10
        (-77.629, 0.15, None),
        (45.344, 2.32, (1.51633, 64.1)),
        (95.466, 4.34, None),
        (71.584, 3.4, (1.71999, 50.2)),
        (-95.385, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (-98.572, 1.4, (1.883, 40.8)),
        (156.199, 2.1, None),
        (-42.174, 1.05, (1.72342, 38)),
        (25.07, 6.84, (1.84666, 23.9)),  # 20
        (-115.748, 0.5, None),
        (INF, d22, None),
        (32.371, 7.53, (1.497, 81.5)),
        (-24.237, 1.2, (1.84666, 23.9)),
        (-37.055, 0.2, None),  # 25
        (134.864, 1.2, (1.834, 37.2)),
        (23.381, 6.06, (1.497, 81.5)),
        (-91.831, 0.15, None),
        (-225.022, 2.5, (1.6935, 53.2)),
        (-141.436, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7639430B2/embodiment-1")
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
