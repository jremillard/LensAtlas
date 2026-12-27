"""US10942335B2/embodiment-6: wide-angle lens, 7 elements, 3.56 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.56 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.975, 0.381, (1.545, 56.1)),  # 1
    (7.168, 0.089, None),
    (INF, 0.194, None),  # 3: stop
    (-7.817, 0.486, (1.544, 56)),
    (-2.042, -0.21, None),  # 5
    (INF, 0.25, None),
    (150.586, 0.318, (1.614, 26)),
    (3.535, 0.247, None),
    (15.203, 0.525, (1.566, 37.4)),
    (5.992, 0.207, None),  # 10
    (-6.413, 1.169, (1.544, 56)),
    (-1.109, 0.04, None),
    (-2.678, 0.48, (1.639, 23.5)),
    (-5.002, 0.04, None),
    (1.15, 0.52, (1.534, 55.9)),  # 15
    (0.725, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.4492, -2.5026e-03, -1.0751e-03, -2.4151e-02, 1.5368e-02, -1.3378e-02, 6.6034e-03, 0.0, 0.0, 0.0),
    2: (-1.2011, -2.761e-02, -5.9318e-03, -6.5544e-02, 1.1548e-01, -1.0486e-01, 4.8201e-02, 0.0, 0.0, 0.0),
    4: (-52.467, -6.047e-02, 2.2314e-02, -2.8678e-01, 7.7655e-01, -1.068e+00, 5.4004e-01, 0.0, 0.0, 0.0),
    5: (-2.8149, 3.2247e-02, -2.5114e-01, 4.1478e-02, 4.1127e-01, -5.685e-01, 2.1931e-01, 0.0, 0.0, 0.0),
    7: (90.0, 3.1612e-02, -3.175e-01, 4.9276e-01, -7.6993e-01, 8.6043e-01, -5.7882e-01, 1.5634e-01, 0.0, 0.0),
    8: (-13.54, -4.516e-02, 7.7044e-02, -1.4369e-01, 1.4222e-01, -7.9095e-02, 2.3526e-02, -2.9525e-03, 0.0, 0.0),
    9: (-20.888, -1.195e-01, 8.2991e-02, -1.2126e-01, 1.389e-01, -7.6297e-02, 2.004e-02, -2.0678e-03, 0.0, 0.0),
    10: (2.0313, -7.5534e-02, -1.099e-02, 3.7644e-02, -6.0535e-03, -1.3142e-02, 5.8801e-03, -6.8299e-04, 0.0, 0.0),
    11: (-0.063016, -4.965e-02, -3.7888e-02, 6.5657e-02, 6.4036e-02, -1.233e-01, 7.21e-02, -2.0631e-02, 2.9576e-03, -1.7038e-04),
    12: (-1.886, -3.8162e-02, 9.6683e-03, -7.0962e-03, 5.8352e-04, 4.4226e-03, -2.4357e-03, 5.4803e-04, -5.8287e-05, 2.4303e-06),
    13: (-12.649, 1.5644e-01, -6.604e-02, 1.2175e-02, -1.4728e-04, -4.8987e-04, 1.1631e-04, -1.2629e-05, 6.805e-07, -1.4703e-08),
    14: (-89.993, 1.8694e-01, -9.8232e-02, 2.9049e-02, -5.7466e-03, 7.6966e-04, -6.8057e-05, 3.7785e-06, -1.1879e-07, 1.6075e-09),
    15: (-1.0212, -1.7257e-01, 6.4407e-02, -2.0046e-02, 3.971e-03, -4.8109e-04, 3.5818e-05, -1.6018e-06, 3.9486e-08, -4.1222e-10),
    16: (-2.6123, -6.4747e-02, 2.8049e-02, -9.6424e-03, 2.0802e-03, -2.7845e-04, 2.3218e-05, -1.1734e-06, 3.2864e-08, -3.9099e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10942335B2/embodiment-6")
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
