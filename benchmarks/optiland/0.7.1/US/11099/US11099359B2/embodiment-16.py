"""US11099359B2/embodiment-16: miniature camera lens, 4 elements, 3.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3942, None),  # 1: stop
    (1.4713, 0.6371, (1.546, 54.11)),
    (6.4597, 0.0625, None),
    (6.1469, 0.2137, (1.666, 20.37)),
    (3.0117, 0.2924, None),  # 5
    (INF, 0.3111, (1.546, 54.11)),
    (INF, 0.1379, None),
    (INF, 0.2813, (1.645, 23.53)),
    (INF, 0.4317, None),
    (15.12, 0.5862, (1.5461, 54.1)),  # 10
    (-1.1756, 0.1553, None),
    (-2.8917, 0.4001, (1.536, 55.87)),
    (1.2697, 0.5784, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.2924, None),  # 15
    (INF, 0.001526, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.2247, 7.6382e-02, 6.0378e-02, -2.1027e-01, 4.0446e-01, -4.7464e-01, 3.1247e-01, -9.5144e-02, -1.4107e-02, 1.1842e-02),
    3: (-8.6511, -9.3177e-02, -2.6436e-01, 2.6416e+00, -1.0197e+01, 2.3242e+01, -3.3244e+01, 2.9155e+01, -1.4293e+01, 2.9915e+00),
    4: (-11.8106, -1.2344e-01, -1.422e-01, 2.9827e+00, -1.2669e+01, 3.1232e+01, -4.8433e+01, 4.6427e+01, -2.502e+01, 5.7773e+00),
    5: (-0.7786, -1.2121e-01, 1.6794e+00, -1.4563e+01, 8.0081e+01, -2.6543e+02, 5.3768e+02, -6.5178e+02, 4.3451e+02, -1.2247e+02),
    6: (0.0, -1.0801e-01, 2.2802e-01, -2.4786e+00, 1.3865e+01, -4.7677e+01, 9.9797e+01, -1.2451e+02, 8.4885e+01, -2.4183e+01),
    7: (0.0, -1.5321e-01, 2.274e-01, -1.2344e+00, 4.4701e+00, -1.0759e+01, 1.6349e+01, -1.5212e+01, 7.9468e+00, -1.7667e+00),
    8: (-69.0, -2.1535e-01, -6.1833e-02, 5.109e-01, -1.1481e+00, 1.6472e+00, -1.4755e+00, 7.9323e-01, -2.1751e-01, 1.7227e-02),
    9: (-68.9935, -1.6297e-01, -1.1574e-01, 5.0518e-01, -9.6785e-01, 1.1985e+00, -8.764e-01, 3.6709e-01, -8.2416e-02, 7.7432e-03),
    10: (-33.3518, 3.4982e-02, -3.1529e-02, -2.8951e-02, 4.0236e-02, -4.4371e-02, 2.6684e-02, -7.8301e-03, 1.0816e-03, -5.6021e-05),
    11: (-7.8233, -2.3469e-02, 2.0199e-01, -2.4924e-01, 1.6071e-01, -7.5835e-02, 2.6937e-02, -6.2873e-03, 8.169e-04, -4.41e-05),
    12: (-1.7391, -6.7375e-02, 3.5584e-02, -1.3022e-02, 7.4751e-03, -2.9358e-03, 6.4159e-04, -7.8281e-05, 5.0392e-06, -1.3391e-07),
    13: (-11.1588, -9.4765e-02, 4.7889e-02, -1.8416e-02, 3.766e-03, -8.5696e-05, -1.3901e-04, 3.0383e-05, -2.6474e-06, 8.542e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-16")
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
