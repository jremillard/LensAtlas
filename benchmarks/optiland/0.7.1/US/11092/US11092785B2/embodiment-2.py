"""US11092785B2/embodiment-2: miniature camera lens, 5 elements, 3.65 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.65 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.304, None),  # 1: stop
    (1.313, 0.589, (1.542, 62.9)),
    (5.537, 0.127, None),
    (-55.985, 0.212, (1.669, 19.5)),
    (7.318, 0.143, None),  # 5
    (INF, 0.131, None),
    (191.205, 0.379, (1.566, 37.4)),
    (66.52, 0.385, None),
    (4.987, 0.386, (1.582, 30.2)),
    (14.938, 0.331, None),  # 10
    (3.095, 0.64, (1.534, 55.9)),
    (1.404, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.361, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.096438, -2.4309e-02, 6.3861e-02, -3.1702e-01, 6.4689e-01, -8.8444e-01, 6.0999e-01, -2.1272e-01, 0.0, 0.0),
    3: (6.5071, -9.7493e-02, -1.4112e-01, 8.3914e-01, -2.6984e+00, 4.7168e+00, -4.3259e+00, 1.5838e+00, 0.0, 0.0),
    4: (99.0, -1.0333e-01, 1.2748e-01, 1.2442e+00, -4.9328e+00, 9.6861e+00, -9.6292e+00, 3.8266e+00, 0.0, 0.0),
    5: (-43.484, -5.8075e-02, 5.5024e-01, -1.21e+00, 4.3195e+00, -9.3477e+00, 1.0915e+01, -4.9873e+00, 0.0, 0.0),
    7: (-99.0, -3.0287e-01, 2.8045e-01, -1.0074e+00, 3.2636e+00, -7.2161e+00, 8.7239e+00, -4.0819e+00, 0.0, 0.0),
    8: (99.0, -1.8951e-01, -6.4183e-01, 3.8909e+00, -1.3091e+01, 2.7205e+01, -3.5355e+01, 2.795e+01, -1.2175e+01, 2.2252e+00),
    9: (-33.482, 2.2447e-02, -4.2043e-01, 1.0153e+00, -1.9449e+00, 2.3971e+00, -1.978e+00, 1.041e+00, -3.0392e-01, 3.6712e-02),
    10: (-99.0, -7.2088e-02, -4.7039e-02, 1.8774e-01, -3.1107e-01, 2.4587e-01, -1.0095e-01, 2.173e-02, -2.1939e-03, 6.7214e-05),
    11: (-2.5697, -4.2763e-01, 2.0137e-01, -2.038e-02, -1.3477e-02, 5.993e-03, -1.1444e-03, 1.1789e-04, -6.2502e-06, 1.274e-07),
    12: (-0.98825, -3.7168e-01, 2.5377e-01, -1.4307e-01, 5.734e-02, -1.5308e-02, 2.6051e-03, -2.6822e-04, 1.5143e-05, -3.5925e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092785B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
