"""US11143845B2/embodiment-3: miniature camera lens, 6 elements, 5.96 mm, f/2.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.96 / 2.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.672, None),  # 1: stop
    (1.826, 0.977, (1.545, 56.1)),
    (5.308, 0.282, None),
    (-16.326, 0.2, (1.679, 18.4)),
    (6.019, 0.152, None),  # 5
    (INF, -0.074, None),
    (4.292, 0.54, (1.582, 30.2)),
    (-187.97, 0.293, None),
    (205.339, 0.257, (1.669, 19.4)),
    (-194.932, 0.531, None),  # 10
    (INF, 0.28, (1.582, 30.2)),
    (INF, 0.446, None),
    (-36.756, 0.617, (1.679, 18.4)),
    (200.803, 0.352, None),
    (-3.227, 0.552, (1.544, 56)),  # 15
    (INF, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.27505, -1.23e-02, 2.2869e-02, -3.7015e-02, 2.7962e-02, -8.8047e-03, -2.2977e-04, 5.2244e-04, 0.0, 0.0),
    3: (5.8907, -6.4528e-03, 3.108e-02, -7.4526e-02, 1.0211e-01, -6.8259e-02, 1.9125e-02, 0.0, 0.0, 0.0),
    4: (89.708, -1.8772e-02, 4.7342e-02, -3.4733e-02, 1.5091e-02, -2.1122e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-49.554, -3.0504e-02, 1.0032e-01, -1.3186e-01, 1.7886e-01, -1.635e-01, 8.7508e-02, -1.9881e-02, 0.0, 0.0),
    7: (0.25351, -5.5211e-02, 2.7858e-02, 1.1638e-02, -3.7718e-02, 3.585e-02, -1.2919e-02, 1.4377e-03, 0.0, 0.0),
    8: (0.0, -2.4998e-02, -8.6058e-04, -2.1722e-02, 2.5441e-02, -1.6677e-02, 3.9941e-03, -6.9809e-05, 0.0, 0.0),
    9: (10.0, -4.5413e-02, -1.8718e-01, 3.9503e-01, -5.0054e-01, 3.4504e-01, -1.2271e-01, 1.7241e-02, 0.0, 0.0),
    10: (-1.0, -4.7305e-02, -1.0133e-01, 1.6116e-01, -1.4592e-01, 7.1584e-02, -1.6348e-02, 1.3521e-03, 0.0, 0.0),
    11: (0.0, 1.1533e-02, -9.157e-02, 5.2424e-02, -2.059e-02, 4.5101e-03, -3.7672e-04, 2.6462e-06, 0.0, 0.0),
    12: (0.0, 3.4039e-02, -6.8377e-02, 3.5118e-02, -9.1416e-03, 1.3267e-03, -1.0174e-04, 3.116e-06, 0.0, 0.0),
    13: (22.823, -4.3586e-02, 3.5759e-03, -1.4606e-03, 1.0337e-03, -2.3345e-04, 2.445e-05, -1.2872e-06, 3.2201e-08, -3.0417e-10),
    14: (-90.0, -4.6543e-02, 7.6355e-03, -2.0722e-03, 1.011e-03, -3.4198e-04, 6.5049e-05, -6.7242e-06, 3.5339e-07, -7.3944e-09),
    15: (-1.1056, -3.4668e-02, 1.5261e-02, -1.6472e-03, -2.3009e-04, 8.8488e-05, -1.1295e-05, 7.4573e-07, -2.5392e-08, 3.5125e-10),
    16: (0.0, -3.894e-02, 1.436e-02, -3.486e-03, 5.0696e-04, -4.3733e-05, 2.1083e-06, -5.5106e-08, 1.2148e-09, -2.9282e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11143845B2/embodiment-3")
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
