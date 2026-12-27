"""US11598935B2/embodiment-11: wide-angle lens, 9 elements, 4.91 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.91 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.974, 0.49, (1.639, 23.5)),  # 1
    (8.403, 0.03, None),
    (2.054, 0.65, (1.566, 37.4)),
    (3.071, 0.282, None),
    (INF, 0.106, None),  # 5: stop
    (10.118, 0.25, (1.607, 26.6)),
    (7.71, 0.096, None),
    (-36.039, 0.786, (1.544, 56)),
    (-2.21, 0.03, None),
    (-14.198, 0.355, (1.639, 23.5)),  # 10
    (-7.818, 0.052, None),
    (-16.996, 0.282, (1.669, 19.5)),
    (6.464, 0.857, None),
    (-4.637, 0.371, (1.705, 14)),
    (-4.677, 0.126, None),  # 15
    (-3.622, 1.042, (1.559, 40.4)),
    (-1.056, 0.177, None),
    (9.722, 0.602, (1.639, 23.5)),
    (1.148, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.264, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (35.774, 4.0601e-02, -1.1707e-02, 5.366e-03, -1.2089e-03, -1.382e-04, 2.0408e-04, -6.2267e-05, 8.3542e-06, -4.2796e-07, 0.0, 0.0),
    2: (23.181, 5.8646e-02, -4.9023e-02, 7.0804e-02, -6.6766e-02, 4.4323e-02, -1.9986e-02, 5.9429e-03, -1.0227e-03, 6.8562e-05, 0.0, 0.0),
    3: (0.21341, -2.7128e-03, -3.8213e-02, 5.9916e-02, -4.8482e-02, 2.1379e-02, -3.9351e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-7.4643, 5.448e-03, -2.9464e-03, -1.044e-02, 4.9934e-02, -1.1255e-01, 1.4263e-01, -1.0219e-01, 3.832e-02, -5.8739e-03, 0.0, 0.0),
    6: (0.0, -3.9646e-02, -1.249e-02, -9.8735e-04, -8.7028e-04, 1.4471e-03, -1.3207e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.9417e-02, -1.1486e-03, -1.3672e-02, 1.2746e-02, -5.304e-03, 1.0533e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-1.0, -9.0353e-04, 6.1162e-03, -6.3434e-03, -3.6766e-03, 6.0278e-03, -1.3616e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-7.64, -1.1135e-01, 5.9761e-02, -2.1571e-02, -1.4156e-02, 1.8112e-02, -7.3213e-03, 1.1867e-03, 0.0, 0.0, 0.0, 0.0),
    10: (36.668, -2.9516e-02, -5.7901e-02, 8.9447e-02, -9.962e-02, 6.0446e-02, -1.9817e-02, 2.7109e-03, 0.0, 0.0, 0.0, 0.0),
    11: (20.145, 1.0278e-01, -2.7114e-01, 2.6279e-01, -1.623e-01, 6.3451e-02, -1.4604e-02, 1.5261e-03, 0.0, 0.0, 0.0, 0.0),
    12: (38.252, 6.2669e-02, -1.75e-01, 1.5958e-01, -7.8256e-02, 2.1693e-02, -3.144e-03, 1.8463e-04, 0.0, 0.0, 0.0, 0.0),
    13: (5.0512, -5.0299e-02, 2.1301e-02, -1.5155e-02, 1.3296e-02, -8.6896e-03, 3.4453e-03, -8.0673e-04, 1.0276e-04, -5.4031e-06, 0.0, 0.0),
    14: (-4.9734, -1.7701e-02, 1.8344e-02, -4.0442e-02, 3.3423e-02, -1.574e-02, 4.4559e-03, -7.0166e-04, 4.6659e-05, 0.0, 0.0, 0.0),
    15: (0.0, -5.6697e-02, 9.6587e-02, -9.8387e-02, 5.6419e-02, -2.0293e-02, 4.6899e-03, -6.712e-04, 5.3892e-05, -1.8524e-06, 0.0, 0.0),
    16: (-0.035211, -1.145e-01, 1.4531e-01, -1.1528e-01, 5.8452e-02, -1.8825e-02, 3.8351e-03, -4.7726e-04, 3.3062e-05, -9.7687e-07, 0.0, 0.0),
    17: (-3.7044, -9.2335e-02, 6.0704e-02, -3.4952e-02, 1.4752e-02, -3.9687e-03, 6.6967e-04, -6.8968e-05, 3.9704e-06, -9.8077e-08, 0.0, 0.0),
    18: (0.91826, -2.5802e-02, 5.6123e-03, -1.3075e-03, 2.016e-04, -1.7702e-05, 7.6153e-07, 1.525e-09, -1.8774e-09, 9.3004e-11, -2.0296e-12, 1.7462e-14),
    19: (-5.3302, -2.2012e-02, 6.6653e-03, -1.7253e-03, 3.2452e-04, -4.3579e-05, 4.1415e-06, -2.7602e-07, 1.2607e-08, -3.7534e-10, 6.549e-12, -5.0647e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-11")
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
