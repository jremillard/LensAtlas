"""US8599498B2/table-13: miniature camera lens, 5 elements, 5.08 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.08 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.403957, 1.032, (1.544, 55.9)),  # 1
    (-11.975371, 0.07, None),
    (3.368716, 0.415, (1.614, 25.6)),
    (1.28788, 0.224, None),
    (INF, 0.073, None),  # 5: stop
    (32.925096, 1.308, (1.544, 55.9)),
    (-1.728227, 0.467, None),
    (-302.236702, 0.391, (1.607, 26.6)),
    (1000.0, 0.512, None),
    (-1.780382, 0.847, (1.544, 55.9)),  # 10
    (-24.390244, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.348618, 3.77036e-03, -1.26794e-03, 9.07561e-04, -1.59916e-04, -5.87421e-05, 0.0, 0.0),
    2: (-20.0, 1.23963e-02, 5.33511e-03, -6.88388e-03, 2.58305e-03, -3.57936e-04, 0.0, 0.0),
    3: (-2.81273, -1.03029e-01, 5.79647e-02, -8.30148e-03, -5.69145e-04, -2.31691e-04, 0.0, 0.0),
    4: (0.231916, -1.57378e-01, 9.00249e-02, -1.17293e-02, 1.76621e-01, 8.20698e-02, 0.0, 0.0),
    6: (6.22669, -1.10292e-02, -2.17692e-01, 8.82021e-01, -1.80251e+00, 1.53165e+00, 0.0, 0.0),
    7: (-2.11614, -1.3293e-01, -1.40989e-02, 4.09316e-02, -5.40967e-02, 1.53839e-02, 0.0, 0.0),
    8: (20.0, -1.37076e-01, -5.18178e-02, 7.21959e-02, -2.42024e-02, -1.60105e-02, 8.68884e-03, 0.0),
    9: (450992.0, -6.19679e-02, -5.20863e-02, 7.6185e-02, -4.20107e-02, 1.18587e-02, -1.66871e-03, 0.0),
    10: (0.316816, -1.32263e-02, -1.53579e-03, 1.16394e-02, 2.41981e-04, -2.86766e-04, -2.45942e-04, 1.32261e-05),
    11: (-164.795, -4.91316e-02, 4.1031e-03, -6.27601e-04, 1.48395e-04, -3.30844e-05, -7.42664e-06, 2.05482e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8599498B2/table-13")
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
