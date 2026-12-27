"""US9835822B2/embodiment-3: miniature camera lens, 8 elements, 3.97 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.97 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.415, None),  # 1: stop
    (1.766, 0.65, (1.544, 55.9)),
    (25.751, 0.082, None),
    (2.6, 0.22, (1.639, 23.5)),
    (1.495, 0.297, None),  # 5
    (5.377, 0.366, (1.544, 55.9)),
    (-14.478, 0.037, None),
    (-11.768, 0.147, (1.544, 55.9)),
    (8.291, 0.087, None),
    (9.624, 0.354, (1.544, 55.9)),  # 10
    (-11.034, 0.236, None),
    (-2.044, 0.268, (1.639, 23.5)),
    (-3.204, 0.035, None),
    (2.047, 0.419, (1.544, 55.9)),
    (1.843, 0.243, None),  # 15
    (1.346, 0.587, (1.544, 55.9)),
    (1.256, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.243, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.17606, 3.3883e-03, -2.1413e-02, 5.2368e-02, -6.5934e-02, 4.3209e-02, -1.1704e-02, 0.0),
    3: (-50.0, -1.3351e-01, 3.648e-01, -4.9306e-01, 3.7906e-01, -1.5437e-01, 2.4065e-02, 0.0),
    4: (-35.839, -1.7221e-01, 4.0332e-01, -5.1231e-01, 3.8118e-01, -1.5562e-01, 2.6062e-02, 0.0),
    5: (-13.306, 1.1742e-01, -2.3781e-01, 4.8887e-01, -5.538e-01, 3.2179e-01, -6.9334e-02, 0.0),
    6: (-24.164, -1.5095e-02, -1.2905e-02, 2.8967e-02, -5.0574e-02, 2.655e-02, -2.2918e-03, 0.0),
    7: (90.0, -1.6332e-02, -3.5827e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (27.907, -2.6896e-03, -7.749e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (31.895, -1.1708e-02, -2.6165e-02, -6.2458e-03, -8.8311e-03, 1.4562e-04, 0.0, 0.0),
    10: (-90.0, -3.1201e-02, -2.5688e-02, -1.925e-02, 8.8072e-03, 9.6476e-07, 0.0, 0.0),
    11: (69.188, -1.115e-01, 1.1406e-01, -1.0573e-01, -1.1698e-01, 3.0921e-01, -2.0573e-01, 4.5154e-02),
    12: (1.2718, -3.6883e-02, 2.4728e-01, -4.2313e-01, 4.0336e-01, -1.7202e-01, 2.4455e-02, 0.0),
    13: (-9.9934, -1.8828e-01, 2.6313e-01, -3.0195e-01, 2.1802e-01, -8.0454e-02, 1.1693e-02, 0.0),
    14: (-10.051, -4.1773e-02, 3.1988e-02, -8.2642e-02, 5.1053e-02, -1.8106e-02, 2.9196e-03, 0.0),
    15: (-14.423, -1.8604e-02, 1.2534e-02, -2.6769e-02, 1.1185e-02, -1.7156e-03, 8.4354e-05, 0.0),
    16: (-2.7322, -3.8002e-01, 1.909e-01, -5.8388e-02, 1.3534e-02, -2.2724e-03, 2.3092e-04, -1.0325e-05),
    17: (-1.7788, -2.8376e-01, 1.6714e-01, -7.5232e-02, 2.2738e-02, -4.179e-03, 4.1504e-04, -1.6969e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835822B2/embodiment-3")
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
