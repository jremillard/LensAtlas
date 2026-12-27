"""US10444471B2/embodiment-8: miniature camera lens, 8 elements, 3.64 mm, f/1.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.64 / 1.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.544, None),  # 1: stop
    (1.612, 0.677, (1.545, 56.1)),
    (3.556, 0.118, None),
    (1.964, 0.149, (1.669, 19.5)),
    (1.885, 0.184, None),  # 5
    (INF, 0.113, None),
    (11.665, 0.543, (1.559, 40.4)),
    (-2.219, 0.013, (1.485, 53.2)),
    (-4.528, 0.275, (1.669, 19.5)),
    (17.097, 0.262, None),  # 10
    (4.699, 0.312, (1.669, 19.5)),
    (2.107, 0.08, None),
    (2.385, 0.503, (1.639, 23.5)),
    (-2.176, 0.287, None),
    (-226.627, 0.276, (1.584, 28.2)),  # 15
    (1.179, 0.4, None),
    (INF, 0.08, (1.517, 64.2)),
    (INF, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6181, 8.4019e-03, 4.1504e-02, -4.2061e-02, 2.1521e-02, 3.1476e-03, -3.0345e-03, 0.0, 0.0, 0.0),
    3: (-16.993, -1.1332e-01, 2.6103e-01, -4.2369e-01, 4.6701e-01, -2.7774e-01, 6.5232e-02, 0.0, 0.0, 0.0),
    4: (-5.0545, -2.8179e-01, 1.9979e-01, -1.9298e-02, 7.2934e-02, -1.5879e-01, 7.0531e-02, 0.0, 0.0, 0.0),
    5: (-8.0358, -1.2949e-01, -1.2124e-02, 2.0103e-01, -4.0085e-02, -1.8123e-01, 1.0074e-01, 0.0, 0.0, 0.0),
    7: (71.161, -5.1764e-02, -1.524e-02, -1.601e-01, 3.8492e-01, -3.9107e-01, 1.3451e-01, 0.0, 0.0, 0.0),
    8: (-2.0854, -5.9816e-01, 2.0787e+00, -3.9683e+00, 5.0114e+00, -3.6527e+00, 1.0513e+00, 0.0, 0.0, 0.0),
    9: (16.274, -3.8837e-01, 4.9556e-01, 1.3043e-01, -1.1128e+00, 1.5397e+00, -1.0747e+00, 2.9861e-01, 0.0, 0.0),
    10: (0.0, -1.4914e-01, 1.9448e-01, -3.3447e-01, 3.4183e-01, -1.9182e-01, 4.4813e-02, 0.0, 0.0, 0.0),
    11: (5.0428, -2.9104e-01, 5.2982e-01, -7.664e-01, 6.2931e-01, -3.0311e-01, 7.5575e-02, -7.1192e-03, 0.0, 0.0),
    12: (-9.6634, -3.7609e-01, 4.9556e-01, -5.7399e-01, 3.8057e-01, -1.3586e-01, 2.5059e-02, -1.9029e-03, 0.0, 0.0),
    13: (-0.017457, -6.0236e-02, -1.5744e-01, 3.5163e-01, -4.9382e-01, 3.4771e-01, -1.3134e-01, 2.7491e-02, -3.0155e-03, 1.3516e-04),
    14: (-24.231, 1.2236e-01, -6.633e-02, -5.8317e-03, -1.5979e-02, 2.396e-02, -1.022e-02, 1.9753e-03, -1.7426e-04, 5.2516e-06),
    15: (-22.849, -3.4214e-01, 1.2594e-01, 2.6802e-02, -2.9476e-02, 8.7008e-03, -1.2826e-03, 9.4277e-05, -2.3106e-06, -4.8427e-08),
    16: (-7.5982, -2.288e-01, 1.6842e-01, -8.8772e-02, 3.2541e-02, -7.9734e-03, 1.2512e-03, -1.1941e-04, 6.3022e-06, -1.4177e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10444471B2/embodiment-8")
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
