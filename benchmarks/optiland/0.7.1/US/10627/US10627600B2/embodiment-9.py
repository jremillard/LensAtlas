"""US10627600B2/embodiment-9: miniature camera lens, 7 elements, 4.59 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.59 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.978, 0.26, (1.544, 56)),  # 1
    (6.62, -0.009, None),
    (INF, 0.268, None),  # 3: stop
    (6.49, 0.783, (1.518, 63.5)),
    (-3.691, 0.02, None),  # 5
    (3.717, 0.232, (1.614, 26)),
    (2.165, 0.822, None),
    (-193.424, 0.358, (1.688, 18.7)),
    (7.356, 0.112, None),
    (-7.5, 0.756, (1.544, 56)),  # 10
    (-1.919, 0.02, None),
    (9.086, 0.832, (1.529, 45.4)),
    (-198.807, 0.67, None),
    (12.957, 0.418, (1.544, 56)),
    (1.733, 0.625, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.203, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-6.8209, -3.5103e-02, -7.3504e-03, -1.3023e-02, 1.0265e-02, -1.7466e-03, 0.0, 0.0, 0.0, 0.0),
    2: (-32.451, -4.2803e-02, -2.1263e-02, 1.1972e-02, -3.2305e-04, -1.2862e-04, 0.0, 0.0, 0.0, 0.0),
    4: (4.5615, -1.4965e-02, -1.4983e-02, 1.9085e-02, -6.8504e-03, 5.8713e-04, 0.0, 0.0, 0.0, 0.0),
    5: (-28.423, -4.9385e-02, 1.938e-02, -1.162e-02, 3.7802e-03, -6.3336e-04, 0.0, 0.0, 0.0, 0.0),
    6: (0.36251, -9.2112e-02, 4.8797e-02, -2.9352e-02, 8.7826e-03, -8.0274e-04, 0.0, 0.0, 0.0, 0.0),
    7: (-0.55884, -1.2075e-01, 7.7638e-02, -4.9437e-02, 1.8111e-02, -3.5761e-03, 2.7612e-04, 0.0, 0.0, 0.0),
    8: (99.0, -7.6767e-02, -3.9806e-03, 4.4068e-03, 2.6464e-03, -2.7067e-03, 5.0275e-04, 0.0, 0.0, 0.0),
    9: (2.7398, -1.1464e-01, 4.1528e-02, -1.4685e-02, 4.6073e-03, -1.2033e-03, 1.5165e-04, 0.0, 0.0, 0.0),
    10: (-3.8271, -9.3687e-02, 1.2693e-01, -7.8466e-02, 2.915e-02, -6.4647e-03, 8.0167e-04, -4.3746e-05, 0.0, 0.0),
    11: (-0.9691, 2.8674e-02, -1.719e-02, 1.6457e-02, -9.8477e-03, 3.3895e-03, -5.601e-04, 3.4477e-05, 0.0, 0.0),
    12: (-72.96, 9.529e-02, -7.6233e-02, 3.887e-02, -1.7064e-02, 5.916e-03, -1.4622e-03, 2.3334e-04, -2.1323e-05, 8.4346e-07),
    13: (-99.0, 6.3117e-02, -3.3929e-02, 6.9275e-03, -3.4749e-04, -1.7081e-04, 4.6338e-05, -5.4473e-06, 3.2316e-07, -7.8589e-09),
    14: (0.26953, -7.8096e-02, 4.3624e-03, 2.3133e-03, -3.5027e-04, -3.0526e-06, 4.5957e-06, -4.3907e-07, 1.783e-08, -2.7804e-10),
    15: (-4.2104, -5.6229e-02, 1.363e-02, -2.4555e-03, 3.6333e-04, -3.9527e-05, 2.8273e-06, -1.2352e-07, 2.9833e-09, -3.0633e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627600B2/embodiment-9")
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
