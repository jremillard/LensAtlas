"""US10948695B2/embodiment-9: miniature camera lens, 7 elements, 4.76 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.76 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.653, None),  # 1: stop
    (1.917, 0.617, (1.545, 56.1)),
    (3.769, 0.035, None),
    (2.2, 0.24, (1.669, 19.5)),
    (1.567, 0.128, None),  # 5
    (2.61, 0.613, (1.544, 56)),
    (14.248, 0.193, None),
    (INF, 0.286, None),
    (49.295, 0.34, (1.669, 19.5)),
    (14.102, 0.242, None),  # 10
    (108.909, 0.33, (1.639, 23.5)),
    (-40.37, 0.18, None),
    (5.666, 0.431, (1.614, 26)),
    (5.249, 0.254, None),
    (2.869, 0.635, (1.534, 55.9)),  # 15
    (1.804, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.063273, 2.2875e-03, -3.2715e-03, 8.3099e-03, -1.0134e-02, 5.1818e-03, -1.1249e-03, 0.0, 0.0),
    3: (3.8324, -6.1223e-02, 2.0898e-01, -2.8649e-01, 1.999e-01, -7.754e-02, 1.6173e-02, -1.5483e-03, 0.0),
    4: (0.18223, -1.6416e-01, 3.0095e-01, -4.0017e-01, 2.9631e-01, -1.249e-01, 2.9104e-02, -3.0214e-03, 0.0),
    5: (-0.16364, -1.4514e-01, 1.5886e-01, -1.6704e-01, 8.8008e-02, -1.8869e-02, 3.2879e-04, 0.0, 0.0),
    6: (0.50349, -1.6194e-02, 3.6136e-02, -1.9676e-02, 1.3009e-03, 2.3232e-03, 2.9265e-04, 0.0, 0.0),
    7: (10.96, -1.1435e-02, 5.613e-02, -1.6435e-01, 2.7122e-01, -2.3605e-01, 1.0376e-01, -1.747e-02, 0.0),
    9: (0.0, -9.4486e-02, 1.4678e-01, -4.3962e-01, 6.9866e-01, -6.3862e-01, 3.0636e-01, -6.0061e-02, 0.0),
    10: (-1.5038, -9.0183e-02, 1.1393e-01, -2.3752e-01, 2.6715e-01, -1.7727e-01, 6.239e-02, -8.6624e-03, 0.0),
    11: (0.0, -5.6893e-02, 8.6151e-02, -1.3821e-01, 1.2255e-01, -6.8417e-02, 1.9178e-02, -1.9865e-03, 0.0),
    12: (0.0, 3.9588e-03, -1.1128e-01, 1.3659e-01, -8.8101e-02, 3.0645e-02, -5.3498e-03, 3.6643e-04, 0.0),
    13: (-0.6261, 1.0229e-01, -2.5248e-01, 2.213e-01, -1.2876e-01, 4.5953e-02, -9.3433e-03, 9.9131e-04, -4.2599e-05),
    14: (-0.37242, 2.6007e-02, -7.0933e-02, 4.1449e-02, -1.6529e-02, 4.3068e-03, -6.6656e-04, 5.4931e-05, -1.845e-06),
    15: (-1.0, -2.4422e-01, 9.457e-02, -2.0575e-02, 2.8087e-03, -2.4037e-04, 1.2535e-05, -4.0906e-07, 8.5237e-09),
    16: (-1.0, -2.092e-01, 9.5829e-02, -3.6625e-02, 9.7764e-03, -1.6615e-03, 1.6926e-04, -9.3714e-06, 2.1616e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948695B2/embodiment-9")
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
