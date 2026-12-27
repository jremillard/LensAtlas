"""US10656383B2/embodiment-10: wide-angle lens, 6 elements, 2.72 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.72 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.283, 0.368, (1.545, 56.1)),  # 1
    (-2.279, 0.039, None),
    (1.453, 0.281, (1.639, 23.3)),
    (1.202, 0.233, None),
    (INF, 0.11, None),  # 5: stop
    (4.893, 0.605, (1.544, 56)),
    (-2.096, -0.166, None),
    (INF, 0.39, None),
    (-2.147, 0.28, (1.66, 20.4)),
    (-9.819, 0.276, None),  # 10
    (-3.297, 0.65, (1.544, 56)),
    (-0.577, 0.03, None),
    (2.635, 0.34, (1.544, 56)),
    (0.546, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.616, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-40.619, 1.2686e-01, -7.5206e-02, 4.1736e-02, -1.2744e-02, 1.8403e-03, -8.7912e-05, 0.0),
    2: (-57.763, 1.6574e-01, -1.7773e-01, 1.821e-01, -1.1075e-01, 3.3361e-02, -3.8678e-03, 0.0),
    3: (-1.0557, 1.411e-01, -8.6294e-01, 1.8594e+00, -2.4551e+00, 1.6801e+00, -4.456e-01, 0.0),
    4: (-3.2948, -1.8771e-01, 1.3353e+00, -5.8925e+00, 1.6006e+01, -2.3521e+01, 1.4618e+01, 0.0),
    6: (8.3268, -1.2043e-02, -1.2088e-01, 4.5203e-01, -1.098e+00, 9.4111e-01, -6.0655e-02, 0.0),
    7: (-0.0017273, -2.1747e-01, 5.2296e-02, 2.2051e-01, -1.3956e+00, 3.1702e+00, -3.686e+00, 1.7718e+00),
    9: (1.9284, -5.4828e-01, 7.1024e-01, -1.2502e+00, 3.373e+00, -5.9399e+00, 5.5659e+00, -2.0181e+00),
    10: (59.737, -4.4759e-01, 7.0064e-01, -1.0311e+00, 1.5512e+00, -1.6916e+00, 1.0144e+00, -2.381e-01),
    11: (3.4169, -1.3594e-01, 1.4882e-01, -2.6927e-01, 5.8391e-01, -6.2753e-01, 3.1384e-01, -5.9291e-02),
    12: (-4.4313, -4.0465e-01, 6.791e-01, -9.4252e-01, 8.6832e-01, -4.3065e-01, 1.0642e-01, -1.0441e-02),
    13: (-4.1982, -1.5162e-01, 7.2767e-02, -3.196e-02, 1.0625e-02, -2.096e-03, 2.1703e-04, -9.1577e-06),
    14: (-5.2896, -8.5666e-02, 3.4476e-02, -1.1979e-02, 2.7253e-03, -3.7192e-04, 2.7234e-05, -8.0664e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656383B2/embodiment-10")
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
