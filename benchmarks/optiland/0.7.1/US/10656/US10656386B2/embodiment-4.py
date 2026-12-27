"""US10656386B2/embodiment-4: wide-angle lens, 6 elements, 2.74 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.74 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.272, 0.273, (1.545, 56)),  # 1
    (-8.271, -0.065, None),
    (INF, 0.185, None),  # 3: stop
    (-3.926, 0.497, (1.544, 55.9)),
    (-1.814, -0.234, None),  # 5
    (INF, 0.264, None),
    (1.686, 0.24, (1.66, 20.4)),
    (1.426, 0.472, None),
    (-1.107, 0.281, (1.639, 23.5)),
    (-2.176, 0.03, None),  # 10
    (11.003, 0.756, (1.544, 55.9)),
    (-0.616, 0.03, None),
    (5.635, 0.352, (1.544, 55.9)),
    (0.6, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (13.035, -1.6299e-01, -1.8868e-01, 2.6922e-01, -7.2246e-01, 8.8593e-01, -3.0794e-01, 0.0),
    2: (12.036, -9.0345e-02, -2.3245e-01, 1.0117e-01, 1.8073e-01, -1.6088e-01, 9.6032e-02, 0.0),
    4: (-1.5203, 1.7314e-01, -5.1565e-01, 9.4592e-01, -2.3226e+00, 4.065e+00, -3.9842e+00, 1.3023e+00),
    5: (1.1437, -2.2677e-02, -1.533e-01, 2.8626e-02, 7.6622e-01, -2.3342e+00, 2.7021e+00, -1.1989e+00),
    7: (-20.327, 2.0222e-01, -1.5626e+00, 3.231e+00, -4.7485e+00, 4.0731e+00, -1.5538e+00, 1.3436e-01),
    8: (-3.9507, 1.2662e-02, -5.0898e-01, 9.4591e-01, -1.0321e+00, 7.3033e-01, -3.098e-01, 5.4519e-02),
    9: (-5.837, 4.8853e-02, -5.106e-01, 1.1856e+00, -9.2961e-01, 2.0304e-01, 7.6361e-02, -3.1804e-02),
    10: (-67.441, -2.8019e-01, 7.0754e-01, -1.5437e+00, 1.8989e+00, -1.3575e+00, 5.4144e-01, -9.0199e-02),
    11: (13.509, -2.1861e-01, 4.992e-01, -6.1811e-01, 4.7291e-01, -2.1782e-01, 5.3899e-02, -5.5165e-03),
    12: (-3.6971, -1.0833e-01, -8.1761e-03, 2.8129e-01, -2.4877e-01, 9.3772e-02, -1.6931e-02, 1.2022e-03),
    13: (-6.963, -3.9857e-02, -3.4151e-02, 2.2e-02, -6.5279e-03, 1.3288e-03, -1.6635e-04, 8.8899e-06),
    14: (-5.3743, -5.6991e-02, 1.1169e-02, -8.7704e-04, -4.5389e-04, 1.765e-04, -2.6313e-05, 1.4313e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656386B2/embodiment-4")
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
