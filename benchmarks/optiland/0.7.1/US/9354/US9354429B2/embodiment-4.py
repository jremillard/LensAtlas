"""US9354429B2/embodiment-4: miniature camera lens, 5 elements, 2.86 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.86 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.77, 0.35, (1.544, 55.9)),  # 1
    (-1.44, 0.03, None),
    (1.58, 0.32, (1.642, 22)),  # 3: stop
    (0.88, 0.17, None),
    (3.35, 0.58, (1.544, 55.9)),  # 5
    (-2.25, 0.62, None),
    (-0.64, 0.23, (1.585, 30)),
    (-0.78, 0.03, None),
    (2.15, 0.84, (1.533, 55.7)),
    (1.55, 0.2, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.9441, 1.7469e-02, -9.3502e-03, -3.4098e-03, 4.1752e-02, -4.7041e-02, 1.5725e-02, 0.0),
    2: (-13.794, -3.5593e-02, 7.4087e-02, -1.1143e-01, 1.4714e-01, -1.2136e-01, 4.034e-02, 1.0717e-04),
    3: (-3.7069, -1.2881e-02, -6.7375e-02, -1.6104e-01, 2.1745e-01, -1.8461e-01, 0.0, 0.0),
    4: (-6.0381, 1.5799e-01, -1.8708e-01, -1.9624e-01, 1.9838e-01, -6.2738e-02, -8.6854e-02, 0.0),
    5: (5.6053, 1.3455e-02, 3.1406e-01, -3.1078e-01, -2.1621e-01, 5.1465e-01, -2.3225e-01, 0.0),
    6: (-15.552, -1.4525e-01, 2.3419e-01, -2.463e-01, 2.1064e-01, 0.0, 0.0, 0.0),
    7: (-3.5153, -4.9766e-03, 7.2248e-02, -1.6594e-01, -2.763e-02, 2.3887e-01, -2.5965e-01, 0.0),
    8: (-3.7747, 1.0171e-02, 3.7634e-02, 3.8315e-02, -4.2937e-03, -4.8566e-02, 2.3936e-02, 0.0),
    9: (0.29069, -3.5382e-01, 2.3004e-01, -1.6374e-01, 8.6319e-02, -2.5658e-02, 3.1888e-03, 0.0),
    10: (-13.893, -2.1859e-02, -2.8641e-02, 2.0093e-02, -7.6998e-03, 1.485e-03, -1.1898e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9354429B2/embodiment-4")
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
