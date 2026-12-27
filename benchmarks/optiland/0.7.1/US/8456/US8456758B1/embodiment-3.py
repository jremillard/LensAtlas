"""US8456758B1/embodiment-3: miniature camera lens, 5 elements, 4.3 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.3 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.253, None),  # 1: stop
    (1.48949, 0.569, (1.544, 55.9)),
    (11.2401, 0.077, None),
    (4.8151, 0.248, (1.64, 23.3)),
    (1.87213, 0.272, None),  # 5
    (7.9779, 0.32, (1.544, 55.9)),
    (-5.2681, 0.416, None),
    (-0.86385, 0.271, (1.64, 23.3)),
    (-1.10848, 0.168, None),
    (2.07878, 0.841, (1.544, 55.9)),  # 10
    (1.58958, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.701, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0661957, 1.20139e-03, 1.62367e-02, -9.75371e-02, 1.89099e-01, -1.78283e-01, 1.9572e-02, 0.0),
    3: (14.3813, -9.04028e-02, 1.10983e-01, -1.26997e-01, -7.3957e-03, 4.98353e-03, -1.24324e-02, 0.0),
    4: (-27.5884, -2.37046e-01, 4.70672e-01, -4.85834e-01, 1.84921e-01, -7.23794e-03, 1.55376e-02, 0.0),
    5: (-9.42344, -8.79515e-02, 3.63708e-01, -3.49852e-01, 1.84294e-01, -1.95664e-03, -1.19316e-02, 0.0),
    6: (13.7553, -7.21557e-02, -1.18544e-01, 2.31766e-01, -1.4451e-02, -2.77393e-01, 3.4627e-01, -1.54658e-01),
    7: (-100.0, -1.0825e-02, -1.20923e-01, 1.74457e-01, -3.35362e-02, 8.49447e-04, 2.25726e-05, 0.0),
    8: (-3.27343, 1.29543e-01, -4.14515e-01, 4.56314e-01, -1.53044e-01, 1.04449e-02, -8.72405e-03, 1.02847e-03),
    9: (-0.611864, 1.80987e-01, -1.2845e-01, 4.2693e-02, 6.0471e-02, -7.77789e-03, -2.04224e-02, 5.33899e-03),
    10: (-20.5626, -1.64719e-01, 5.33108e-02, -1.18615e-02, 1.63236e-03, 5.37038e-04, -1.67792e-04, 0.0),
    11: (-10.8918, -8.17154e-02, 2.83519e-02, -8.09382e-03, 1.55298e-03, -1.78897e-04, 7.07618e-06, 3.1523e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-3")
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
