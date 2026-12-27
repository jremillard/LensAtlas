"""US10613297B2/embodiment-10: miniature camera lens, 6 elements, 4.39 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.39 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.311, None),  # 1: stop
    (1.97, 0.538, (1.545, 56.1)),
    (17.794, 0.15, None),
    (-129.829, 0.24, (1.65, 21.4)),
    (6.298, 0.384, None),  # 5
    (-47.351, 0.509, (1.614, 26)),
    (-32.434, 0.288, None),
    (-6.96, 0.808, (1.545, 56.1)),
    (-1.76, 0.313, None),
    (-47.45, 0.638, (1.65, 21.4)),  # 10
    (6.733, 0.85, None),
    (14.598, 0.378, (1.534, 55.9)),
    (2.041, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.184, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.13838, 1.9729e-03, 1.1133e-02, -1.5168e-02, 1.6272e-02, -4.6198e-03, -1.0145e-03, 9.2202e-08),
    3: (90.0, -2.4219e-02, 3.5243e-03, 9.5944e-02, -1.824e-01, 1.4227e-01, -4.3606e-02, 0.0),
    4: (-90.0, -7.3782e-02, 1.2456e-01, -6.0645e-02, -4.4533e-02, 5.954e-02, -1.8711e-02, 0.0),
    5: (-89.806, -2.2403e-02, 6.7487e-02, -2.4681e-02, -4.8307e-02, 4.3887e-02, -1.2917e-02, 0.0),
    6: (84.369, -1.2166e-01, 2.2341e-02, -4.026e-02, -2.7996e-02, 1.0442e-01, -1.1055e-01, 3.4831e-02),
    7: (-90.0, -9.197e-02, 3.3487e-02, -5.474e-02, 6.0184e-02, -3.4587e-02, 1.0981e-02, -1.2645e-03),
    8: (2.6067, -3.2433e-02, 2.1876e-02, -3.0355e-02, 1.9929e-02, -4.6375e-03, 3.7168e-04, 0.0),
    9: (-0.71047, 1.7382e-02, -5.6157e-03, -8.7173e-03, 5.4726e-03, -8.4988e-04, -4.1953e-04, 1.6813e-04),
    10: (-90.0, -3.8008e-03, -1.4284e-02, -3.7075e-03, 4.9663e-03, -1.9238e-03, 2.5527e-04, 0.0),
    11: (3.3037, -1.5594e-02, -1.1162e-02, 5.0512e-03, -1.021e-03, 7.2933e-05, 4.4474e-06, -6.8397e-07),
    12: (-5.3252, -1.4055e-01, 3.9911e-02, -9.3667e-03, 3.3809e-03, -9.4909e-04, 1.3385e-04, -7.296e-06),
    13: (-0.56679, -1.4545e-01, 5.1367e-02, -1.568e-02, 3.2642e-03, -4.2862e-04, 3.1126e-05, -9.4871e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10613297B2/embodiment-10")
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
