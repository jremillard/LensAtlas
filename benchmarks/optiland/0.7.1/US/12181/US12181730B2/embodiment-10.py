"""US12181730B2/embodiment-10: telephoto lens, 6 elements, 14 mm, f/3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 14 / 3.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.4644, 6.672, (1.544, 56)),  # 1
    (27.5634, 1.0, None),
    (INF, -0.342, None),  # 3: stop
    (5.39, 1.816, (1.544, 56)),
    (-6.623, 0.03, None),  # 5
    (41.605, 0.487, (1.582, 30.2)),
    (2.605, 1.338, None),
    (-13.053, 1.041, (1.544, 56)),
    (-4.563, 0.039, None),
    (4.87, 0.932, (1.713, 12.4)),  # 10
    (4.403, 0.077, None),
    (1.701, 0.352, (1.534, 56)),
    (1.568, 1.68, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 6.47, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.72098, -1.4355e-03, -1.7313e-04, 2.4599e-05, -5.2156e-06, 0.0, 0.0, 0.0),
    5: (0.0, 8.7428e-03, 1.0436e-03, -1.0091e-03, 2.351e-04, -2.1242e-05, 0.0, 0.0),
    6: (89.998, -2.6645e-02, 1.2664e-02, -4.9677e-03, 1.2035e-03, -1.4942e-04, 6.7554e-06, 0.0),
    7: (-0.3278, -3.373e-02, 1.1728e-02, -5.9637e-03, 1.7407e-03, -2.5602e-04, 1.4627e-05, 0.0),
    8: (0.0, 4.1558e-02, -1.0725e-02, 1.7979e-03, -3.682e-04, 7.0781e-05, -6.0305e-06, 0.0),
    9: (1.5061, 3.5263e-02, -9.4949e-03, 1.9847e-03, -4.0588e-04, 6.7709e-05, -5.0931e-06, 0.0),
    10: (2.6731, -5.2103e-03, 8.229e-04, -2.7359e-04, 1.0295e-04, -6.2885e-05, 1.5212e-05, -1.2778e-06),
    11: (2.865, -1.3567e-02, 6.1233e-03, -2.8464e-03, 1.0716e-03, -4.3041e-04, 1.0283e-04, -9.7691e-06),
    12: (-0.46809, -3.8449e-02, -9.8801e-03, 9.1948e-04, -2.1259e-04, 1.7167e-04, -3.439e-05, 1.0682e-06),
    13: (-1.5438, -1.993e-02, -5.9077e-03, -1.4495e-03, 1.6468e-03, -3.7665e-04, 2.8089e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12181730B2/embodiment-10")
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
