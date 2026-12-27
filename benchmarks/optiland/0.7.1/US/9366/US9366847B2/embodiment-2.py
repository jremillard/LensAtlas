"""US9366847B2/embodiment-2: miniature camera lens, 7 elements, 4.88 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.88 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.345, None),  # 1: stop
    (2.492, 0.498, (1.544, 55.9)),
    (4.096, 0.1, None),
    (5.326, 0.664, (1.544, 55.9)),
    (-14.943, 0.05, None),  # 5
    (3.018, 0.26, (1.639, 23.5)),
    (1.906, 0.631, None),
    (29.807, 0.944, (1.544, 55.9)),
    (-2.022, 0.067, None),
    (-1.642, 0.65, (1.639, 23.5)),  # 10
    (-1.738, 0.229, None),
    (-3.652, 0.4, (1.639, 23.5)),
    (-4.337, 0.509, None),
    (-90.991, 0.5, (1.583, 30.2)),
    (2.068, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.7451, 1.0276e-02, 5.0161e-03, -4.7219e-03, 7.5324e-04, 7.7979e-04, -2.5945e-04, 9.9514e-06),
    3: (-19.655, -1.7113e-02, 6.771e-03, -4.9153e-03, 4.9011e-03, 5.1669e-04, -5.7063e-04, -5.1546e-06),
    4: (-0.2577, -4.1113e-02, 2.4687e-02, -1.748e-02, 1.213e-02, -7.7254e-04, -1.4847e-03, 2.6379e-04),
    5: (-1.0, 7.6708e-03, -9.882e-03, 5.245e-03, -7.4098e-03, 5.3379e-03, -2.102e-03, 2.9899e-04),
    6: (-1.3273, -8.0332e-02, 2.8575e-02, -2.7172e-02, 1.5269e-02, -5.2607e-03, 9.8332e-04, -4.1982e-05),
    7: (-2.1251, -6.5141e-02, 3.3547e-02, -1.6516e-02, 5.6137e-03, -6.7538e-04, -7.2308e-05, 3.2881e-05),
    8: (-1.0, -1.2916e-02, -3.7104e-04, -5.0636e-04, 7.1659e-04, 2.1274e-04, -3.5062e-04, 5.5234e-05),
    9: (-3.639, 4.6925e-02, -6.9878e-02, 4.9275e-02, -2.5903e-02, 9.7449e-03, -2.1545e-03, 1.9954e-04),
    10: (-1.7015, 1.1659e-01, -8.2545e-02, 4.2257e-02, -1.5583e-02, 3.4836e-03, -3.6424e-04, 1.0294e-05),
    11: (-1.6803, 7.6154e-02, -3.1006e-02, 1.0306e-02, -4.0548e-03, 8.4339e-04, -5.9982e-05, -2.0939e-07),
    12: (-20.0, -2.721e-02, 2.8341e-02, -1.8703e-02, 6.5928e-03, -1.6661e-03, 2.357e-04, -1.2301e-05),
    13: (0.65216, -3.1242e-02, 2.1812e-02, -7.3064e-03, 1.1931e-03, -4.3125e-05, -8.4472e-06, 6.7621e-07),
    14: (4.7498, -1.0723e-01, 2.6057e-02, -2.1234e-03, -2.6011e-05, 1.4789e-05, -8.2708e-07, 1.331e-08),
    15: (-7.1215, -3.8828e-02, 8.0516e-03, -8.5785e-04, 2.0475e-05, 2.7881e-06, -1.7148e-07, 1.9342e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366847B2/embodiment-2")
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
