"""US8824058B2/example-4: zoom lens, 8 elements, 3.2 to 7.99 mm, f/1.85 to 3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d9, d17
    1: (3.2, 1.85, 12.04, 7.09, 0.0),
    2: (7.99, 3.1, 3.55, 0.95, 6.14),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, -4.3060144e-04, 1.43624994e-03, -3.55884451e-05, -3.08553414e-05, 2.83817696e-06, 1.7958638e-07, -3.24112553e-08, 1.20108913e-09, 5.15204525e-10, -6.86137874e-11, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -2.45942098e-03, 2.89828666e-03, -3.71151955e-04, -2.14177604e-05, 3.61955608e-06, 5.91009605e-07, 1.81447671e-08, -1.28743984e-08, -1.5124454e-09, 2.22680423e-10, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.76814202e-03, -1.21678337e-03, 6.06179046e-04, -8.58569578e-05, -4.99796243e-06, 6.97601547e-07, 1.81003252e-07, 4.91247208e-09, -4.43304548e-10, -2.94072014e-10, 3.45122935e-11, -1.4337407e-11, -3.18348899e-12, 3.91257516e-13),
    11: (0.0, 1.62203935e-03, -2.45116314e-04, 3.88478822e-04, -2.21235612e-05, -9.42747893e-06, 1.19048864e-06, -6.305766e-08, 6.49947884e-09, 3.66517494e-09, 5.85100526e-11, -1.74157715e-10, 2.94645898e-11, -4.90574065e-13, -6.76391292e-13),
}  # fmt: skip


def rows(d8, d9, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (17.7205, 0.8, (1.7859, 44.2)),  # 1
        (8.786, 3.01, None),
        (-36.6744, 2.61, (1.53389, 56)),
        (-19.6099, 0.39, None),
        (421.7536, 0.7, (1.7859, 44.2)),  # 5
        (5.9262, 2.47, None),
        (8.0207, 1.54, (1.92286, 18.9)),
        (11.4973, d8, None),
        (INF, d9, None),  # 9: stop
        (11.3062, 1.5, (1.53389, 56)),  # 10
        (55.2334, 0.1, None),
        (9.4789, 4.16, (1.497, 81.5)),
        (-11.265, 0.92, None),
        (14.8237, 0.7, (1.92286, 20.9)),
        (6.0417, 0.94, None),  # 15
        (16.2485, 2.19, (1.51742, 52.4)),
        (-15.4996, d17, None),
        (INF, 1.01, (1.51633, 64.1)),
        (INF, 6.85, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8824058B2/example-4")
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
