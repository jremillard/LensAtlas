"""US11598935B2/embodiment-7: miniature camera lens, 9 elements, 6.74 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.74 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.719, None),  # 1: stop
    (2.653, 1.016, (1.544, 56)),
    (16.304, 0.03, None),
    (6.84, 0.252, (1.669, 19.5)),
    (4.114, 0.49, None),  # 5
    (13.271, 0.25, (1.66, 20.4)),
    (9.023, 0.213, None),
    (255.563, 0.484, (1.544, 56)),
    (-21.711, -0.076, None),
    (INF, 0.281, None),  # 10
    (-71.842, 0.429, (1.544, 56)),
    (-6.542, 0.04, None),
    (-8.196, 0.388, (1.584, 28.2)),
    (125.614, 0.43, None),
    (10.227, 0.405, (1.642, 22.5)),  # 15
    (9.566, 0.305, None),
    (5.184, 0.87, (1.559, 40.4)),
    (-34.696, 0.702, None),
    (-7.691, 0.682, (1.559, 40.4)),
    (4.078, 0.5, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6344, 5.0326e-03, 1.2156e-03, -8.3765e-04, 7.0408e-04, -3.1662e-04, 7.4471e-05, -7.7163e-06, 0.0, 0.0),
    3: (-98.009, -3.1444e-03, 7.8923e-03, -6.2594e-03, 3.1104e-03, -9.7349e-04, 1.7105e-04, -1.3556e-05, 0.0, 0.0),
    4: (-3.509, -1.0242e-02, 9.9379e-03, -4.7832e-03, 2.0328e-03, -4.2357e-04, 3.8308e-05, 0.0, 0.0, 0.0),
    5: (1.6069, -9.4693e-03, 3.425e-03, -2.0737e-05, 2.0033e-04, 4.4109e-05, 9.297e-06, 0.0, 0.0, 0.0),
    6: (0.00000000000000013053, -2.6042e-02, -1.6767e-03, 9.5461e-04, 1.3237e-03, -3.4588e-04, -2.6787e-06, 0.0, 0.0, 0.0),
    7: (9.7944, -2.1989e-02, -1.2458e-03, -5.5245e-04, 2.5511e-03, -7.1734e-04, 5.0934e-05, 0.0, 0.0, 0.0),
    8: (-1.0, -3.3613e-03, -4.5661e-03, 6.3908e-03, -1.0872e-02, 9.0474e-03, -3.9997e-03, 9.2931e-04, -8.7601e-05, 0.0),
    9: (99.0, -8.6213e-03, -1.659e-02, 2.1496e-02, -1.878e-02, 1.0193e-02, -3.3307e-03, 6.1269e-04, -4.7878e-05, 0.0),
    11: (-1.0, 1.865e-03, -4.0324e-02, 3.2934e-02, -2.1042e-02, 9.1456e-03, -2.3135e-03, 3.2277e-04, -2.2837e-05, 6.4957e-07),
    12: (5.3458, 8.0594e-02, -1.3641e-01, 1.1066e-01, -5.6795e-02, 1.8492e-02, -3.5814e-03, 3.6863e-04, -1.5236e-05, 0.0),
    13: (-0.76161, 3.8545e-02, -9.9425e-02, 9.1659e-02, -4.6979e-02, 1.4501e-02, -2.6572e-03, 2.6547e-04, -1.1119e-05, 0.0),
    14: (-1.0, -3.2531e-02, 6.9859e-04, 4.6921e-03, -2.3106e-03, 5.3909e-04, -8.6e-05, 1.3683e-05, -1.6356e-06, 8.1882e-08),
    15: (-0.7847, -4.9171e-03, -3.9405e-03, -2.4622e-05, -1.1366e-04, 1.4146e-04, -4.6571e-05, 6.3748e-06, -3.0919e-07, 0.0),
    16: (-15.47, -1.6845e-02, 3.4233e-03, -1.9062e-03, 1.7466e-04, 1.3087e-04, -4.976e-05, 7.799e-06, -5.9116e-07, 1.768e-08),
    17: (-0.55689, -1.9858e-02, -2.1534e-03, 9.5908e-04, -2.9915e-04, 8.703e-05, -1.6565e-05, 1.7912e-06, -1.0266e-07, 2.4778e-09),
    18: (-1.0, 1.7764e-02, -1.1235e-02, 2.4702e-03, -2.6802e-04, 1.0363e-05, 7.2313e-07, -1.0268e-07, 4.6071e-09, -7.6087e-11),
    19: (-0.60654, -1.6197e-02, -2.7133e-03, 1.4209e-03, -2.132e-04, 1.7535e-05, -8.8245e-07, 2.7196e-08, -4.7278e-10, 3.5483e-12),
    20: (-1.2092, -3.0619e-02, 4.3816e-03, -4.5887e-04, 3.4186e-05, -1.8161e-06, 6.7012e-08, -1.6085e-09, 2.251e-11, -1.4222e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-7")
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
