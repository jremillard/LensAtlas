"""US10627600B2/embodiment-5: wide-angle lens, 7 elements, 3.51 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.51 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.557, 0.366, (1.545, 56.1)),  # 1
    (-178.253, -0.03, None),
    (INF, 0.174, None),  # 3: stop
    (9.721, 0.583, (1.544, 56)),
    (-2.745, 0.01, None),  # 5
    (5.249, 0.239, (1.642, 22.5)),
    (2.05, 0.453, None),
    (4.134, 0.193, (1.669, 19.5)),
    (4.28, 0.35, None),
    (-3.329, 0.563, (1.544, 56)),  # 10
    (-1.104, 0.01, None),
    (45.07, 0.54, (1.614, 26)),
    (4.629, 0.4, None),
    (2.104, 0.316, (1.566, 37.4)),
    (1.025, 0.5, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.76265, -8.8804e-02, -2.4311e-02, 1.9201e-03, 1.3661e-02, -3.2335e-03, 0.0, 0.0),
    2: (-99.0, -1.4979e-01, 2.2292e-02, 6.3667e-02, -5.6271e-02, 1.8086e-02, 0.0, 0.0),
    4: (36.486, -7.4776e-02, 3.435e-02, 4.0244e-02, -4.4731e-02, 1.6839e-03, 0.0, 0.0),
    5: (-28.357, -1.1648e-01, 9.7155e-02, -1.3643e-01, 8.4897e-02, -2.3938e-02, 0.0, 0.0),
    6: (2.5158, -1.5928e-01, 1.4573e-01, -2.1779e-01, 1.3955e-01, -2.8469e-02, 0.0, 0.0),
    7: (0.151, -2.3225e-01, 2.4395e-01, -2.7673e-01, 1.7784e-01, -6.0254e-02, 7.7867e-03, 0.0),
    8: (5.9527, -1.6372e-01, 1.4018e-01, -2.7745e-01, 2.7662e-01, -1.4061e-01, 2.7064e-02, 0.0),
    9: (2.9628, -1.7729e-01, 2.1858e-01, -3.3077e-01, 2.4603e-01, -9.3716e-02, 1.4792e-02, 0.0),
    10: (0.79696, -1.895e-01, 4.6316e-01, -3.9107e-01, 6.8382e-02, 7.8508e-02, -4.3875e-02, 6.7003e-03),
    11: (-1.0596, 1.3513e-01, -1.2578e-01, 1.774e-01, -1.9443e-01, 1.1409e-01, -3.2782e-02, 3.7266e-03),
    12: (-76.364, 2.1604e-01, -2.4229e-01, 1.3052e-01, -5.0719e-02, 1.4562e-02, -2.7685e-03, 2.383e-04),
    13: (1.6024, 8.4277e-02, -1.1521e-01, 4.9977e-02, -1.2724e-02, 1.9529e-03, -1.626e-04, 5.5167e-06),
    14: (-7.7339, -1.3713e-01, -6.8948e-04, 1.5794e-02, -4.3547e-03, 5.3907e-04, -3.2824e-05, 7.9538e-07),
    15: (-3.7084, -1.1675e-01, 3.2256e-02, -4.6578e-03, 4.0242e-04, -2.9634e-05, 2.1069e-06, -7.5486e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627600B2/embodiment-5")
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
