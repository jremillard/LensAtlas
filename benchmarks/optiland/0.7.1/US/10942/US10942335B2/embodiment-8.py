"""US10942335B2/embodiment-8: wide-angle lens, 7 elements, 2.74 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.74 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.576, 0.31, (1.587, 59.5)),  # 1
    (-150.0, 0.019, None),
    (INF, 0.204, None),  # 3: stop
    (-6.513, 0.361, (1.544, 56)),
    (-1.727, -0.143, None),  # 5
    (INF, 0.188, None),
    (18.837, 0.193, (1.584, 28.2)),
    (2.33, 0.192, None),
    (7.907, 0.347, (1.566, 37.4)),
    (4.222, 0.165, None),  # 10
    (-4.901, 0.881, (1.544, 56)),
    (-0.826, 0.063, None),
    (-1.872, 0.3, (1.639, 23.3)),
    (-3.398, 0.084, None),
    (0.865, 0.347, (1.534, 55.9)),  # 15
    (0.532, 0.75, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-9.4566, -5.6113e-02, -6.2767e-03, -2.7314e-01, 4.9395e-01, -4.2876e-01, 1.7426e-01, 0.0, 0.0, 0.0),
    2: (-90.0, -1.0832e-01, -3.2835e-02, -2.7367e-01, 1.3706e+00, -2.308e+00, 1.4654e+00, 0.0, 0.0, 0.0),
    4: (-90.0, -1.3806e-01, 2.6727e-01, -1.5895e+00, 4.3817e+00, -6.8528e+00, 3.3171e+00, 0.0, 0.0, 0.0),
    5: (-3.8865, 5.77e-03, -5.9564e-01, 1.5025e-01, 1.0257e+00, -2.0009e+00, 4.6978e-01, 0.0, 0.0, 0.0),
    7: (-90.0, -3.3207e-02, -7.4625e-01, 1.7925e+00, -7.1405e+00, 1.6909e+01, -2.1597e+01, 1.0944e+01, 0.0, 0.0),
    8: (-12.252, -8.9684e-02, 2.6181e-01, -9.6537e-01, 1.7122e+00, -1.6635e+00, 8.6485e-01, -1.914e-01, 0.0, 0.0),
    9: (-12.257, -2.5971e-01, 4.0167e-01, -1.2424e+00, 2.51e+00, -2.5178e+00, 1.2421e+00, -2.4417e-01, 0.0, 0.0),
    10: (3.2787, -1.9593e-01, 5.386e-02, 1.3768e-02, 2.5758e-01, -5.4009e-01, 3.3187e-01, -6.4365e-02, 0.0, 0.0),
    11: (1.9831, -1.1712e-01, -1.8e-01, 5.2685e-01, 7.9409e-01, -2.8203e+00, 2.9321e+00, -1.4848e+00, 3.7568e-01, -3.8075e-02),
    12: (-1.8852, -8.8708e-02, 4.89e-02, -1.1395e-01, 1.5958e-01, -9.0423e-02, 3.9538e-02, -1.8406e-02, 5.6041e-03, -6.7928e-04),
    13: (-13.151, 3.5385e-01, -2.4791e-01, 6.3053e-02, 1.2871e-02, -1.6207e-02, 5.7191e-03, -1.0215e-03, 9.3011e-05, -3.427e-06),
    14: (-85.814, 4.6069e-01, -4.4207e-01, 2.3823e-01, -8.5758e-02, 2.0884e-02, -3.3646e-03, 3.4158e-04, -1.9706e-05, 4.9066e-07),
    15: (-1.0278, -4.1901e-01, 2.8962e-01, -1.6694e-01, 6.0463e-02, -1.3327e-02, 1.8018e-03, -1.4613e-04, 6.5191e-06, -1.2281e-07),
    16: (-2.602, -1.451e-01, 1.0666e-01, -6.3766e-02, 2.3909e-02, -5.5528e-03, 8.0153e-04, -6.9848e-05, 3.3505e-06, -6.7588e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10942335B2/embodiment-8")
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
