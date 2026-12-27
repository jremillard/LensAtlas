"""US11531191B2/embodiment-4: wide-angle lens, 8 elements, 6.92 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.92 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.52, None),  # 1: stop
    (3.025, 0.617, (1.529, 58.1)),
    (5.083, 0.273, None),
    (6.663, 0.335, (1.701, 14.9)),
    (6.698, 0.308, None),  # 5
    (INF, -0.229, None),
    (13.746, 0.771, (1.529, 58.1)),
    (-28.965, 0.603, None),
    (384.615, 0.357, (1.701, 14.9)),
    (-270.27, 0.397, None),  # 10
    (-4.124, 0.54, (1.614, 26)),
    (-7.394, 0.135, None),
    (3.28, 0.597, (1.534, 55.9)),
    (4.432, 0.787, None),
    (4.293, 0.69, (1.534, 55.9)),  # 15
    (23.317, 0.669, None),
    (17.343, 0.653, (1.534, 55.9)),
    (2.618, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.305, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.47794, -2.0099e-03, -2.9098e-03, 1.6022e-03, -5.1804e-04, 2.9442e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-4.6342, 2.5112e-03, -1.1234e-02, 1.1041e-02, -5.3315e-03, 1.1565e-03, -9.2007e-05, 0.0, 0.0, 0.0),
    4: (-0.23512, -1.0316e-02, -1.4852e-02, 1.3502e-02, -4.8627e-03, 4.7934e-04, 1.4113e-04, -2.6647e-05, 0.0, 0.0),
    5: (-8.3218, 7.5911e-03, -2.1102e-02, 8.8839e-03, 2.9118e-03, -3.6096e-03, 1.0981e-03, -1.113e-04, 0.0, 0.0),
    7: (19.389, 2.0964e-02, -1.8738e-02, 6.4343e-03, 2.5567e-03, -2.7704e-03, 7.9431e-04, -7.5663e-05, 0.0, 0.0),
    8: (-16.671, -1.0546e-03, 3.3293e-04, 7.2179e-04, -1.5345e-03, 9.8342e-04, -2.7305e-04, 2.8542e-05, 0.0, 0.0),
    9: (99.0, -1.8843e-02, 5.069e-03, -7.6602e-03, 2.9108e-03, -5.3195e-04, 3.0871e-05, 2.1669e-06, 0.0, 0.0),
    10: (-99.0, 1.125e-02, -2.469e-02, 1.9831e-02, -1.0915e-02, 3.5875e-03, -6.8615e-04, 7.0577e-05, -2.9701e-06, 0.0),
    11: (-0.33755, 6.0108e-02, -5.2049e-02, 3.1309e-02, -1.1685e-02, 2.6919e-03, -3.7427e-04, 2.8926e-05, -9.6327e-07, 0.0),
    12: (-0.05234, 1.7067e-02, -2.1978e-02, 9.465e-03, -2.445e-03, 4.1727e-04, -4.3758e-05, 2.4735e-06, -5.6885e-08, 0.0),
    13: (-12.302, 9.7025e-03, -2.6186e-03, 4.9563e-04, -1.8582e-04, 3.9e-05, -4.428e-06, 2.7886e-07, -9.115e-09, 1.2017e-10),
    14: (-4.0423, -2.1823e-02, 1.24e-02, -3.7168e-03, 6.2018e-04, -6.4483e-05, 4.2448e-06, -1.7054e-07, 3.7928e-09, -3.5655e-11),
    15: (-1.0079, 3.0771e-03, -5.5287e-03, 1.0549e-03, -1.8319e-04, 2.2032e-05, -1.5359e-06, 5.9999e-08, -1.2265e-09, 1.0234e-11),
    16: (8.104, 2.5717e-02, -7.8438e-03, 9.4492e-04, -6.535e-05, 2.8848e-06, -8.5212e-08, 1.7016e-09, -2.1923e-11, 1.4364e-13),
    17: (0.48613, -4.4613e-02, 8.7943e-03, -9.0648e-04, 5.5978e-05, -2.1748e-06, 5.3304e-08, -7.9078e-10, 6.3506e-12, -2.0355e-14),
    18: (-6.0744, -2.3028e-02, 4.1106e-03, -4.4952e-04, 3.1364e-05, -1.4323e-06, 4.2284e-08, -7.7286e-10, 7.9323e-12, -3.4937e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11531191B2/embodiment-4")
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
