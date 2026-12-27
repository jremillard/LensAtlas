"""US10935766B2/embodiment-2: wide-angle lens, 7 elements, 2.47 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.47 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (-100.0, 0.3, (1.515, 56.4)),  # 1
    (1.603, 0.319, None),
    (1.414, 0.285, (1.566, 37.4)),
    (2.4, 0.407, None),
    (INF, -0.04, None),  # 5: stop
    (4.243, 0.794, (1.544, 56)),
    (-3.627, 0.122, None),
    (INF, 0.1, None),
    (8.11, 0.621, (1.544, 56)),
    (-3.92, 0.204, None),  # 10
    (-1.009, 0.27, (1.66, 20.4)),
    (-2.503, 0.025, None),
    (1.89, 0.727, (1.544, 56)),
    (-5.303, 0.113, None),
    (1.12, 0.419, (1.66, 20.4)),  # 15
    (0.827, 0.9, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 1.391e-02, 1.7506e-02, -1.603e-02, 7.1646e-03, -1.8176e-03, 2.4789e-04, -1.3865e-05, 0.0, 0.0),
    2: (-1.2324, -6.9754e-02, 5.0992e-02, -3.2374e-02, 9.6391e-03, -9.7594e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.27915, -5.1511e-02, -2.062e-02, 7.7832e-03, 8.735e-02, -7.1831e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-2.5497, 1.5586e-01, -1.2512e-01, 5.5293e-01, -6.4584e-01, 4.9997e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-3.7461, -6.9829e-03, -5.4802e-02, 7.6638e-02, -6.7546e-02, -1.087e-02, 0.0, 0.0, 0.0, 0.0),
    7: (-99.0, -4.4556e-01, 5.3468e-01, -7.3277e-01, 5.8071e-01, -2.1085e-01, 0.0, 0.0, 0.0, 0.0),
    9: (32.603, -2.5447e-01, 1.6196e-01, -3.6869e-01, 6.4488e-01, -4.7219e-01, 6.1502e-02, 4.2307e-02, 0.0, 0.0),
    10: (-0.70108, -2.1551e-01, -8.8441e-02, 1.4181e-01, -7.5129e-02, 9.2532e-02, -1.1327e-01, 4.4756e-02, 0.0, 0.0),
    11: (-1.781, -8.5638e-02, 1.3075e-02, 2.1155e-01, -3.3137e-01, 9.3323e-02, 8.1293e-02, -3.6064e-02, 0.0, 0.0),
    12: (0.62636, -1.6734e-01, 2.2897e-01, 7.647e-02, -3.3953e-01, 2.7562e-01, -9.3694e-02, 1.1793e-02, 0.0, 0.0),
    13: (-6.7919, 2.6935e-02, -2.2884e-02, -1.548e-02, 1.2739e-02, -3.2222e-03, 3.3442e-04, -1.1483e-05, 0.0, 0.0),
    14: (-35.617, 3.4609e-01, -2.9163e-01, 1.2922e-01, -3.4866e-02, 5.6632e-03, -5.1117e-04, 1.9488e-05, 0.0, 0.0),
    15: (-1.3192, -2.6598e-01, 1.8325e-01, -9.486e-02, 3.1575e-02, -6.9583e-03, 1.2273e-03, -2.0461e-04, 2.4417e-05, -1.2596e-06),
    16: (-3.3759, -1.0816e-01, 7.8071e-02, -4.2436e-02, 1.4422e-02, -3.0238e-03, 3.8801e-04, -2.9661e-05, 1.2457e-06, -2.228e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935766B2/embodiment-2")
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
