"""US12800881B2/embodiment-1: wide-angle lens, 6 elements, 3.26 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.26 / 1.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.9569, 1.057, (1.553, 37.4)),  # 1
    (48.9091, 2.009, None),
    (INF, 0.198, None),  # 3: stop
    (-14.5297, 0.772, (1.535, 56)),
    (-4.2265, 0.05, None),  # 5
    (-10.4979, 0.4, (1.616, 23.5)),
    (26.8596, 0.176, None),
    (7.833, 2.917, (1.535, 56)),
    (7.201, 0.095, None),
    (3.9016, 2.342, (1.526, 56)),  # 10
    (-2.6086, -1.587, None),
    (INF, 1.637, None),
    (2.9981, 1.112, (1.616, 23.5)),
    (1.7007, 2.495, None),
    (INF, 0.4, (1.508, 64.2)),  # 15
    (INF, 0.234, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.573279, 3.13911e-02, -5.20061e-03, 8.27884e-04, -9.44348e-05, 7.07083e-06, -3.04352e-07, 5.70454e-09),
    2: (-90.0, 3.79267e-02, -5.74456e-03, 2.24185e-03, -6.88248e-04, 1.39821e-04, -1.1315e-05, 0.0),
    4: (16.844, 5.88044e-03, -3.30982e-03, 1.59862e-03, -8.60836e-04, 0.0, 0.0, 0.0),
    5: (-3.5767, -8.49313e-03, -1.51039e-02, 1.05897e-02, -3.89198e-03, 4.35054e-04, 0.0, 0.0),
    6: (-49.3345, -2.50691e-02, -1.37033e-02, 1.25339e-02, -4.31113e-03, 5.30993e-04, 0.0, 0.0),
    7: (70.7232, -2.55674e-02, 3.7121e-03, 1.48455e-03, -4.64659e-04, 3.57449e-05, 0.0, 0.0),
    8: (3.25361, -1.88239e-02, 4.75443e-03, -6.34947e-04, 4.44835e-05, -1.29148e-06, 0.0, 0.0),
    9: (3.03316, -9.54161e-02, 3.01363e-02, -6.6183e-03, 9.43665e-04, -8.4586e-05, 4.30177e-06, -9.34609e-08),
    10: (-1.06075, -8.23587e-02, 2.63253e-02, -5.33844e-03, 6.96263e-04, -5.68553e-05, 2.61815e-06, -5.12106e-08),
    11: (-0.541597, 2.42235e-02, -4.82514e-03, 9.9638e-04, -1.3716e-04, 1.17735e-05, -5.71229e-07, 1.23039e-08),
    13: (-1.52887, -9.43308e-03, 1.45502e-03, -3.4253e-04, 4.46237e-05, -3.99032e-06, 2.2013e-07, -5.07653e-09),
    14: (-3.26182, -5.45363e-05, 4.33467e-04, -2.55787e-04, 4.31215e-05, -3.77684e-06, 1.70075e-07, -3.08661e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-1")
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
