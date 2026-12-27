"""US10948695B2/embodiment-1: miniature camera lens, 7 elements, 4.67 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.67 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.58, None),  # 1: stop
    (1.91, 0.473, (1.545, 56.1)),
    (3.154, 0.047, None),
    (1.943, 0.229, (1.669, 19.5)),
    (1.512, 0.1, None),  # 5
    (2.482, 0.595, (1.555, 60.3)),
    (14.756, 0.153, None),
    (INF, 0.263, None),
    (-39.172, 0.334, (1.669, 19.5)),
    (-31.768, 0.387, None),  # 10
    (16.903, 0.417, (1.669, 19.5)),
    (7.743, 0.151, None),
    (76.779, 0.351, (1.669, 19.5)),
    (-348.432, 0.118, None),
    (4.322, 1.088, (1.534, 55.9)),  # 15
    (2.197, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.188, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.13625, 4.1655e-04, 5.6857e-03, -5.5485e-03, 5.4235e-04, 9.1908e-04, -4.6688e-04, 0.0, 0.0),
    3: (2.2612, -7.6148e-02, 1.8124e-01, -1.9283e-01, 9.4729e-02, -1.9654e-02, 9.5058e-04, 0.0, 0.0),
    4: (-0.031773, -1.8853e-01, 2.88e-01, -3.1164e-01, 1.7572e-01, -4.7656e-02, 4.8027e-03, 0.0, 0.0),
    5: (-0.16611, -1.7043e-01, 1.9166e-01, -1.8158e-01, 7.638e-02, -6.6649e-03, -2.9692e-03, 0.0, 0.0),
    6: (1.0402, -3.8647e-02, 5.2566e-02, -3.5278e-02, 4.1718e-03, 3.2014e-03, 6.5281e-04, 0.0, 0.0),
    7: (52.883, -1.6359e-02, 4.6647e-02, -1.4502e-01, 2.1702e-01, -1.5261e-01, 4.343e-02, 0.0, 0.0),
    9: (-90.0, -3.702e-02, -7.7482e-02, 1.6087e-01, -1.9837e-01, 1.2133e-01, -2.7139e-02, 0.0, 0.0),
    10: (1.6561, -5.4332e-02, 1.5656e-02, -5.4411e-02, 7.5042e-02, -5.9268e-02, 2.6715e-02, -4.5963e-03, 0.0),
    11: (-76.395, -9.6023e-02, 8.6534e-02, -8.8992e-02, 3.1339e-02, -4.1678e-03, -8.0389e-04, 0.0, 0.0),
    12: (-75.638, -1.2054e-01, 1.5906e-01, -1.702e-01, 9.9774e-02, -3.6218e-02, 7.5708e-03, -6.7089e-04, 0.0),
    13: (90.0, 2.0864e-02, -2.1481e-02, -2.8472e-02, 1.4246e-02, -4.8582e-04, -7.7506e-04, 1.5051e-04, -8.3141e-06),
    14: (-90.0, 5.1134e-02, -3.0556e-02, -2.0319e-02, 2.0095e-02, -6.9751e-03, 1.2612e-03, -1.2031e-04, 4.823e-06),
    15: (-0.47442, -1.4257e-01, 7.3973e-02, -3.4526e-02, 1.1636e-02, -2.4268e-03, 2.9451e-04, -1.9097e-05, 5.1296e-07),
    16: (-0.9183, -1.1405e-01, 4.297e-02, -1.4096e-02, 3.2865e-03, -5.0691e-04, 4.8242e-05, -2.5476e-06, 5.6903e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948695B2/embodiment-1")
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
