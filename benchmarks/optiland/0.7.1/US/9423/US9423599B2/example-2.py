"""US9423599B2/example-2: zoom lens, 9 elements, 1 to 1.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 151.073
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d8, d18, d20; F/4 is assumed, no result depends on it
    1: (1.0, 4.0, 1.531, 0.074, 1.495, -0.000894),
    2: (1.28, 4.0, 0.799, 0.127, 1.696, -0.001951),
    3: (1.5, 4.0, 0.417, 0.178, 1.834, -0.000593),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (0.59756, 3.27341e-01, 2.25163e-01, -6.77775e-01, 5.12427e-01, -2.71038e-01, 1.88275e-01, -1.0157e-01, 2.01266e-01, -3.50013e-01, 2.51833e-01, -5.96811e-02, -1.12713e-02, 5.79712e-03),
    2: (12.0165, 3.68166e-01, -4.63789e-02, 5.2767e-01, -2.54281e+00, 5.04794e+00, -5.67991e+00, 3.03259e+00, 3.25382e-01, -3.78473e-01, -1.84739e+00, 2.68859e+00, -1.57584e+00, 3.73772e-01),
}  # fmt: skip


def rows(d4, d8, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-2.576, 0.213, (1.491, 57.58)),  # 1: stop
        (-4.159, 0.377, None),
        (-7.516, 0.073, (1.4875, 70.23)),
        (1.212, d4, None),
        (5.113, 0.187, (1.834, 37.16)),  # 5
        (-6.425, 1.111, None),
        (1.198, 0.362, (1.6385, 55.38)),
        (-3.136, d8, None),
        (-3.178, 0.051, (1.7552, 27.51)),
        (1.054, 0.03, None),  # 10
        (1.833, 0.134, (1.7725, 49.6)),
        (-3.677, 0.049, None),
        (-1.061, 0.051, (1.5317, 48.84)),
        (2.335, 0.181, None),
        (-5.593, 0.124, (1.6031, 60.64)),  # 15
        (-1.362, 0.009, None),
        (3.772, 0.153, (1.6031, 60.64)),
        (-2.037, d18, None),
        (INF, 0.045, (1.4875, 70.23)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9423599B2/example-2")
    lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
