"""US10197772B2/embodiment-3: camera lens, 5 elements, 5.99 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.99 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.675, 1.232, (1.497, 81.6)),  # 1
    (3.673, 3.306, None),
    (-2.221, 1.065, (1.639, 23.5)),
    (-3.596, 0.08, None),
    (11.782, 2.52, (1.772, 49.6)),  # 5
    (-11.782, 0.145, None),
    (INF, 2.746, None),  # 7: stop
    (5.591, 3.431, (1.534, 55.9)),
    (-4.369, -0.856, None),
    (INF, 0.983, None),  # 10
    (-3.391, 0.834, (1.639, 23.5)),
    (-11.847, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),  # 15
    (INF, 2.268, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.77965, 7.7211e-03, 0.0, 0.0, 0.0),
    4: (-1.0293, 4.1776e-03, 0.0, 0.0, 0.0),
    8: (0.51957, -2.6297e-04, -1.0189e-05, -5.8637e-06, 0.0),
    9: (-0.63626, -1.8987e-03, 7.1706e-04, -3.4402e-05, 0.0),
    11: (-3.6341, -2.7865e-03, 3.9875e-04, 1.2995e-05, -2.2572e-06),
    12: (-5.6783, 8.5502e-03, -8.1453e-04, 8.8724e-05, -4.2475e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
