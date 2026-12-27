"""US9448385B2/embodiment-8: miniature camera lens, 6 elements, 4.11 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.11 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.32, None),  # 1: stop
    (1.479, 0.568, (1.544, 55.9)),
    (-155.451, 0.05, None),
    (-5.732, 0.23, (1.583, 30.2)),
    (7.331, 0.415, None),  # 5
    (7.832, 0.31, (1.608, 25.7)),
    (4.672, 0.262, None),
    (-3.306, 0.506, (1.544, 55.9)),
    (-1.687, 0.254, None),
    (3.544, 0.336, (1.64, 23.3)),  # 10
    (3.132, 0.711, None),
    (-76.923, 0.38, (1.535, 55.7)),
    (2.494, 0.3, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.306, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.15957, -1.2492e-02, 7.5892e-02, -2.3788e-01, 3.255e-01, -1.9389e-01, 0.0, 0.0),
    3: (-70.0, -5.3893e-02, -1.1668e-01, 6.8155e-01, -1.1202e+00, 8.044e-01, -2.3146e-01, 0.0),
    4: (-43.029, -4.7189e-02, -1.3121e-02, 7.378e-01, -1.4996e+00, 1.2893e+00, -3.814e-01, 0.0),
    5: (18.994, 1.8209e-02, 6.3942e-02, 1.8843e-01, -4.6378e-01, 3.5743e-01, 7.8604e-04, 0.0),
    6: (-50.0, -3.0714e-01, 5.1234e-01, -2.5718e+00, 6.827e+00, -1.0414e+01, 8.2898e+00, -2.6002e+00),
    7: (-6.0758, -1.8751e-01, 2.3529e-01, -8.6512e-01, 1.6704e+00, -1.8399e+00, 1.0625e+00, -2.3565e-01),
    8: (-22.371, 1.6088e-02, 8.2061e-02, -1.0619e-01, 4.7866e-02, -7.3709e-03, 0.0, 0.0),
    9: (-1.4883, 2.5735e-02, -6.4806e-03, 4.7927e-03, 5.5093e-02, -5.4965e-02, 1.8923e-02, -2.2967e-03),
    10: (-7.2875, -1.1653e-01, 4.1369e-02, -3.2604e-02, 7.3755e-03, -3.8128e-04, 0.0, 0.0),
    11: (-30.481, -6.5131e-02, -4.4224e-03, 9.0529e-03, -1.0087e-02, 4.5557e-03, -8.7141e-04, 6.2085e-05),
    12: (1.0, -3.057e-01, 1.6628e-01, -5.738e-02, 1.5218e-02, -2.7788e-03, 2.9685e-04, -1.4076e-05),
    13: (-12.807, -1.7512e-01, 9.4642e-02, -4.0636e-02, 1.2564e-02, -2.467e-03, 2.6627e-04, -1.188e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448385B2/embodiment-8")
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
