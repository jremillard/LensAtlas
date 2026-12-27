"""US10627603B2/embodiment-10: miniature camera lens, 6 elements, 8.21 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.21 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.618, 0.657, (1.535, 56.3)),  # 1
    (2.313, 0.349, None),
    (INF, 0.05, None),  # 3: stop
    (2.273, 0.766, (1.544, 55.9)),
    (-1223.079, 0.115, None),  # 5
    (4.164, 0.24, (1.688, 18.7)),
    (2.297, 2.489, None),
    (-13.555, 0.474, (1.688, 18.7)),
    (-8.717, 0.088, None),
    (3.083, 0.514, (1.544, 55.9)),  # 10
    (2.108, 0.557, None),
    (3.645, 0.486, (1.529, 45.4)),
    (3.412, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 1.111, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.68013, -1.0518e-02, 3.929e-04, -1.9244e-04, -6.277e-05, 1.6947e-06, 0.0, 0.0),
    2: (-2.9865, -1.6621e-02, 1.7109e-03, -2.193e-03, 4.3657e-04, -2.6796e-05, 0.0, 0.0),
    4: (-0.66932, -1.3965e-02, 1.1602e-02, -6.4967e-03, 2.5792e-03, -5.0968e-04, 3.99e-05, 0.0),
    5: (-90.0, 3.1755e-02, -7.0822e-03, 2.1596e-03, -4.4917e-04, 4.3216e-04, -1.0549e-04, 0.0),
    6: (-21.495, 8.1593e-03, -2.2077e-02, 1.1554e-02, -2.8881e-03, 6.7859e-04, -1.014e-04, 0.0),
    7: (-2.0477, -3.3532e-02, 6.7424e-03, 9.6748e-04, 1.4354e-04, -3.161e-05, 0.0, 0.0),
    8: (41.718, 1.2133e-02, -6.0619e-04, -8.4285e-04, 3.8381e-05, 3.9131e-05, 0.0, 0.0),
    9: (-88.933, -3.7659e-02, 3.2447e-02, -1.6408e-02, 4.5853e-03, -7.8647e-04, 7.5684e-05, -2.0569e-06),
    10: (-3.3496, -8.1481e-02, 2.8807e-02, -1.0477e-02, 2.1083e-03, -2.6996e-04, 1.3807e-05, 1.543e-06),
    11: (-3.0076, -4.8019e-02, 1.1967e-02, -1.9841e-03, -2.4862e-04, 1.308e-04, -1.8751e-05, 7.983e-07),
    12: (-0.60391, -9.2224e-02, 2.9448e-02, -6.9722e-03, 9.1197e-04, -7.8541e-05, 2.269e-06, -9.1186e-08),
    13: (-11.733, -5.9199e-02, 1.645e-02, -3.5297e-03, 4.1657e-04, -2.8975e-05, 2.0785e-06, -1.1343e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-10")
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
