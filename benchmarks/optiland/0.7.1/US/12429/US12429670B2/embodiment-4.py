"""US12429670B2/embodiment-4: wide-angle lens, 5 elements, 0.85 mm, f/1.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.85 / 1.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.873, 0.671, (1.625, 21.8)),  # 1
    (1.5408, 0.604, None),
    (3.512, 0.576, (1.616, 23.5)),
    (2.3242, 0.717, None),
    (INF, -0.005, None),  # 5: stop
    (5.6408, 0.812, (1.778, 25.5)),
    (-1.5138, 0.108, None),
    (4.0549, 0.547, (1.535, 56)),
    (25.2033, 0.152, None),
    (INF, 0.433, None),  # 10
    (3.85, 0.474, (1.634, 20.4)),
    (-17.0827, 0.407, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.212, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.701258, 8.0462198e-02, -3.4981748e-02, 1.1240813e-02, -2.4728849e-03, 3.6618114e-04, -3.4483973e-05, 1.8515861e-06, -4.2897225e-08, 0.0),
    2: (-0.587271, -9.0895569e-02, 1.5641152e-01, -3.3329938e-01, 3.3636873e-01, -1.8463639e-01, 5.611943e-02, -8.1917525e-03, 3.4888064e-04, 0.0),
    3: (-5.31504, -1.2506982e-01, 1.5396995e-01, -1.3168908e-01, 1.2650537e-01, -8.4624845e-02, 3.1855943e-02, -6.2115352e-03, 0.0, 0.0),
    4: (5.01288, 9.8943344e-02, 1.24287e+00, -8.597368e+00, 5.1134175e+01, -1.7505022e+02, 3.4796953e+02, -3.585484e+02, 1.4515084e+02, 0.0),
    6: (15.2485, -1.477721e-02, 5.7288379e-02, -1.2513447e-01, 5.3630128e-01, -9.351196e-01, 9.3795395e-01, -3.6175782e-01, 0.0, 0.0),
    7: (0.732335, 1.0849443e-01, -1.2040176e-01, 5.2767597e-01, -1.3444916e+00, 2.3532243e+00, -2.1942397e+00, 9.1616101e-01, 0.0, 0.0),
    8: (-0.946968, 7.3648029e-02, -1.1901167e-01, 5.474054e-01, -1.6167451e+00, 3.0785272e+00, -3.5062451e+00, 2.2087415e+00, -5.6687536e-01, 0.0),
    9: (-99.0, -1.5300565e-01, 3.2514727e-02, 1.2305127e+00, -7.4922365e+00, 2.4928993e+01, -4.9891599e+01, 5.9611797e+01, -3.9190036e+01, 1.0969169e+01),
    11: (-7.15132, -3.7684473e-01, 2.9205745e-01, -3.3030592e+00, 1.415922e+01, -3.8046529e+01, 6.3015073e+01, -6.1972794e+01, 3.3373374e+01, -7.5543905e+00),
    12: (-64.497, -6.4858351e-02, -3.3002353e-01, 9.7679986e-01, -2.14632e+00, 3.192998e+00, -3.0139552e+00, 1.7667599e+00, -5.9127411e-01, 8.6781854e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12429670B2/embodiment-4")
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
