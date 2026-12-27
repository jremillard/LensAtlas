"""US10222591B1/embodiment-2: miniature camera lens, 7 elements, 3.891 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.891 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.065, None),  # 1: stop
    (3.161, 0.22, (1.6713, 19.24)),
    (2.196, 0.05, None),
    (2.591, 0.502, (1.7432, 49.3)),
    (-62.375, 0.392, None),  # 5
    (-12.494, 0.354, (2.0018, 19.32)),
    (-7.166, 0.327, None),
    (-11.288, 0.613, (1.6713, 19.24)),
    (4.44, 0.124, None),
    (-9.054, 1.133, (1.5352, 5)),  # 10
    (-0.956, 0.03, None),
    (13.994, 0.364, (1.5352, 56.12)),
    (6.23, 0.072, None),
    (3.631, 0.357, (1.5352, 56.12)),
    (0.959, 0.702, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.9403, -3.8332e-02, -1.5011e-02, -3.591e-03, 7.6957e-04, -5.2646e-03, 3.708e-03, 0.0),
    3: (-3.5915, -5.5681e-02, -2.6167e-02, 3.7408e-03, 5.0996e-03, 1.2545e-02, -5.579e-03, 0.0),
    4: (-1.7799, -4.4141e-02, -1.0653e-02, -2.7608e-04, 1.3127e-02, 8.2495e-03, 3.5741e-03, -4.5229e-03),
    5: (0.0, -5.1447e-02, -6.5526e-03, 5.6887e-03, 9.3923e-03, 6.48e-06, -3.6388e-03, 4.2223e-03),
    6: (81.732, 8.8736e-03, -9.2253e-03, 5.3665e-03, 1.1361e-03, 5.0827e-04, 5.5497e-04, -5.2341e-04),
    7: (-27.642, -8.7897e-03, -5.0144e-03, -8.4562e-03, -5.2594e-04, -1.2029e-03, 2.6335e-04, 5.3314e-04),
    8: (0.0, -1.6113e-01, 1.8612e-02, -3.1641e-02, 7.5842e-03, -1.5088e-03, -5.1779e-03, 5.8671e-03),
    9: (-47.488, -7.7119e-02, 1.3575e-02, 2.8947e-03, -1.0922e-03, 5.3138e-04, 2.4186e-05, -1.9652e-05),
    10: (22.149, -2.4466e-02, 2.6318e-02, -4.9681e-03, 9.341e-04, -1.7498e-05, -1.1376e-04, 2.9019e-05),
    11: (-3.1834, -7.1608e-02, 2.3508e-02, -1.6305e-03, -1.7829e-04, 3.5606e-05, 1.4445e-06, 1.7261e-06),
    12: (7.9528, -2.3507e-02, 3.5275e-04, -7.2163e-05, 8.0938e-06, 1.328e-05, 4.6726e-07, -4.5772e-07),
    13: (-2.0822, -3.496e-04, -1.1411e-04, -4.3609e-05, 7.0914e-07, 4.539e-07, -1.4405e-08, 5.5001e-09),
    14: (-8.7553, -6.2099e-03, -2.6409e-04, 6.531e-05, 1.8882e-06, -2.7633e-08, 8.5073e-09, 0.0),
    15: (-4.7263, -2.0117e-02, 2.7306e-03, -2.6342e-04, 3.8987e-07, 3.1967e-07, 4.0605e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222591B1/embodiment-2")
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
