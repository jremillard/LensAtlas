"""US11460678B2/embodiment-13: wide-angle lens, 7 elements, 1.46 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.46 / 2.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.31, 0.91, (1.544, 56)),  # 1
    (1.912, 0.881, None),
    (5.401, 0.445, (1.626, 22.8)),
    (11.261, 0.269, None),
    (INF, -0.046, None),  # 5: stop
    (3.984, 0.426, (1.595, 26.2)),
    (-13.91, 0.031, None),
    (INF, 0.004, None),
    (3.749, 0.754, (1.543, 62.9)),
    (-2.807, 0.116, None),  # 10
    (-3.523, 0.3, (1.698, 16.3)),
    (26.357, 0.068, None),
    (1.945, 1.099, (1.544, 56)),
    (-3.038, 0.331, None),
    (12.696, 0.631, (1.705, 14)),  # 15
    (2.783, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.441, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-51.775, 5.0416e-02, -1.6153e-02, 3.8119e-03, -6.1866e-04, 6.6745e-05, -4.5115e-06, 1.7162e-07, -2.7353e-09, 0.0),
    2: (-0.66273, 3.3831e-01, -6.1105e-01, 1.565e+00, -2.608e+00, 2.6881e+00, -1.6549e+00, 5.511e-01, -7.5983e-02, 0.0),
    3: (0.0, -5.5116e-02, 2.1533e-03, -3.24e-02, 7.8644e-02, -6.2269e-02, 1.7083e-02, 0.0, 0.0, 0.0),
    4: (34.084, 5.7233e-02, 1.4071e-01, -4.1981e-01, 1.4634e+00, -2.0917e+00, 1.0582e+00, 0.0, 0.0, 0.0),
    6: (0.0, 9.7099e-02, 5.1075e-02, 5.7239e-01, -4.5519e+00, 1.7275e+01, -3.2513e+01, 2.376e+01, 0.0, 0.0),
    7: (0.0, -1.1206e-01, 6.2153e-01, -1.9263e+00, 5.2009e+00, -8.635e+00, 7.8805e+00, -3.1875e+00, 0.0, 0.0),
    9: (0.0, -1.313e-01, 8.9937e-01, -4.4225e+00, 1.8001e+01, -5.1345e+01, 9.7253e+01, -1.1639e+02, 7.9458e+01, -2.366e+01),
    10: (-6.5845, 2.0045e-01, -3.0986e+00, 1.2554e+01, -3.4802e+01, 6.4826e+01, -7.9567e+01, 6.2393e+01, -2.844e+01, 5.669e+00),
    11: (7.9498, 4.2284e-01, -3.4232e+00, 9.4606e+00, -1.5693e+01, 1.1481e+01, 3.3722e+00, -1.1954e+01, 7.8007e+00, -1.7352e+00),
    12: (-1.0, 1.3559e-01, -1.8286e+00, 5.1826e+00, -8.094e+00, 7.4498e+00, -3.9143e+00, 9.8556e-01, -1.5141e-02, -3.0219e-02),
    13: (-7.83, -8.3617e-02, -4.5642e-01, 1.3548e+00, -1.7896e+00, 1.3724e+00, -6.6401e-01, 2.0562e-01, -3.8024e-02, 3.2159e-03),
    14: (0.0, -1.7368e-02, 8.7744e-02, -4.3298e-01, 6.366e-01, -4.2936e-01, 1.3795e-01, -1.4675e-02, -2.0768e-03, 4.4779e-04),
    15: (0.0, -1.2607e-01, 1.2158e-01, -5.3813e-01, 7.1396e-01, -4.3449e-01, 1.2834e-01, -1.4273e-02, -8.6197e-04, 2.2992e-04),
    16: (0.0, -2.5766e-02, -1.2153e-01, 1.0389e-01, -4.3975e-02, 1.1069e-02, -1.7307e-03, 1.6451e-04, -8.6634e-06, 1.9212e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-13")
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
