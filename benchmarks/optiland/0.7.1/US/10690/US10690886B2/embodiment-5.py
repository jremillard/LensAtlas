"""US10690886B2/embodiment-5: miniature camera lens, 7 elements, 4.2 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.42, None),  # 1: stop
    (1.973, 0.63, (1.545, 56)),
    (8.922, 0.035, None),
    (2.177, 0.23, (1.66, 20.4)),
    (1.616, 0.345, None),  # 5
    (INF, 0.125, None),
    (17.865, 0.544, (1.544, 56)),
    (-3.049, 0.04, None),
    (-2.539, 0.29, (1.543, 33.8)),
    (12.317, 0.058, None),  # 10
    (2.922, 0.31, (1.66, 20.4)),
    (3.173, 0.277, None),
    (67.336, 0.792, (1.544, 56)),
    (-1.202, 0.33, None),
    (-4.981, 0.423, (1.534, 55.9)),  # 15
    (1.495, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.397, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.060608, 1.0307e-02, -2.0252e-02, 5.3692e-02, -7.0748e-02, 4.5714e-02, -1.2055e-02, 0.0),
    3: (8.1062, -9.2112e-02, 2.2578e-01, -3.1289e-01, 2.4831e-01, -1.0719e-01, 1.7927e-02, 0.0),
    4: (0.049832, -1.6642e-01, 2.411e-01, -3.0202e-01, 2.5504e-01, -1.2233e-01, 2.4104e-02, 0.0),
    5: (-0.039588, -9.6538e-02, 4.4529e-02, 1.5866e-03, -1.4148e-02, 8.1647e-03, 0.0, 0.0),
    7: (66.347, -4.679e-02, 4.599e-03, -4.9254e-02, -8.5128e-03, 1.9225e-02, 0.0, 0.0),
    8: (-3.25, -9.1551e-02, -1.2422e-01, 2.6944e-01, -2.1428e-01, 9.2057e-02, -1.6837e-02, 0.0),
    9: (-1.2928, 2.4613e-02, -2.8917e-01, 4.5242e-01, -2.4617e-01, 5.0594e-02, -2.0489e-03, 0.0),
    10: (61.771, 7.4971e-03, -9.432e-02, 5.9025e-02, -2.8511e-02, 6.2064e-03, -8.6487e-04, 3.0736e-04),
    11: (-32.451, -5.5258e-02, -5.0047e-02, 1.0078e-01, -1.5425e-01, 9.8776e-02, -2.6524e-02, 2.5454e-03),
    12: (-30.034, -8.5705e-02, 3.9429e-03, 3.1757e-02, -5.374e-02, 3.3115e-02, -8.2929e-03, 7.2937e-04),
    13: (-17.456, -4.6015e-02, 1.4084e-02, -4.5809e-02, 4.7447e-02, -2.2542e-02, 5.204e-03, -4.6557e-04),
    14: (-5.1694, -1.1487e-01, 1.2657e-01, -1.2121e-01, 6.8347e-02, -1.9847e-02, 2.8344e-03, -1.5903e-04),
    15: (-1.1787, -4.4215e-02, -1.1354e-02, 1.122e-02, -2.436e-03, 2.2533e-04, -7.8277e-06, 0.0),
    16: (-8.2631, -6.0343e-02, 2.1483e-02, -6.5713e-03, 1.3643e-03, -1.7331e-04, 1.1813e-05, -3.2376e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690886B2/embodiment-5")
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
