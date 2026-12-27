"""US11971609B2/embodiment-1: miniature camera lens, 8 elements, 5.69 mm, f/1.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.69 / 1.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.538, None),  # 1: stop
    (3.6, 0.763, (1.545, 56.1)),
    (6.56, 0.021, None),
    (2.661, 0.269, (1.66, 20.4)),
    (2.972, 0.493, None),  # 5
    (7.188, 0.27, (1.686, 18.4)),
    (5.189, 0.054, None),
    (INF, 0.181, None),
    (7.478, 0.247, (1.686, 18.4)),
    (7.639, 0.189, None),  # 10
    (-263.852, 1.148, (1.544, 56)),
    (-4.21, 0.344, None),
    (-1.812, 0.352, (1.686, 18.4)),
    (-2.238, 0.02, None),
    (2.013, 0.559, (1.544, 56)),  # 15
    (2.638, 1.087, None),
    (3.611, 0.476, (1.566, 37.4)),
    (1.983, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.568, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.5316, 5.4169e-03, 3.8998e-04, -2.1802e-04, -2.9994e-05, 7.8712e-05, -2.6512e-05, 2.7861e-06, 0.0, 0.0),
    3: (-20.505, -7.7415e-02, 6.9237e-02, -3.9281e-02, 1.4653e-02, -3.3898e-03, 4.3082e-04, -2.2144e-05, 0.0, 0.0),
    4: (-1.9707, -5.3318e-02, 1.1593e-02, 3.8612e-03, -4.9672e-03, 2.2673e-03, -5.2284e-04, 5.0703e-05, 0.0, 0.0),
    5: (0.37561, 1.0895e-02, -6.4746e-02, 5.3696e-02, -2.8295e-02, 9.2818e-03, -1.7469e-03, 1.4354e-04, 0.0, 0.0),
    6: (-1.7851, -1.6493e-02, -1.2145e-02, 6.7648e-03, -4.9306e-03, 2.384e-03, -6.0868e-04, 6.2505e-05, 0.0, 0.0),
    7: (-1.1918, -2.4401e-02, -8.7196e-03, 5.7511e-03, -4.5213e-03, 2.8551e-03, -8.6126e-04, 9.5014e-05, 0.0, 0.0),
    9: (-10.361, -3.0066e-02, -3.4948e-03, 2.1358e-03, -5.0234e-03, 5.0826e-03, -2.1194e-03, 3.7624e-04, -2.4028e-05, 0.0),
    10: (-0.47713, -2.8807e-02, 6.6803e-03, -4.4427e-03, 1.1418e-03, 8.0097e-04, -6.7523e-04, 1.6995e-04, -1.4523e-05, 0.0),
    11: (-99.0, -1.456e-02, 1.3312e-02, -8.93e-03, 5.0014e-03, -2.0569e-03, 3.2985e-04, 3.5672e-05, -1.6208e-05, 1.2987e-06),
    12: (-0.50143, -3.5684e-02, 8.7087e-03, 5.6746e-03, -6.3903e-03, 2.8278e-03, -7.8636e-04, 1.4768e-04, -1.7067e-05, 9.02e-07),
    13: (-1.0728, 6.2857e-02, -6.1731e-02, 5.7559e-02, -3.3452e-02, 1.2189e-02, -2.7249e-03, 3.5929e-04, -2.5386e-05, 7.2451e-07),
    14: (-1.0268, 3.1129e-02, -3.4892e-02, 3.2445e-02, -1.7643e-02, 5.9527e-03, -1.2147e-03, 1.4537e-04, -9.4402e-06, 2.5865e-07),
    15: (-0.99019, -4.7196e-02, 1.3953e-02, -6.5658e-03, 2.0216e-03, -4.4199e-04, 6.8761e-05, -7.1569e-06, 4.3612e-07, -1.145e-08),
    16: (-0.98729, -2.6213e-03, -6.323e-03, 1.1805e-03, -1.1298e-04, 8.8467e-06, -1.0998e-06, 1.2458e-07, -7.5401e-09, 1.7866e-10),
    17: (-0.81861, -9.6059e-02, 1.8905e-02, -2.1049e-03, 1.4038e-04, -4.6316e-06, -1.2279e-08, 4.6079e-09, -8.4513e-12, -3.0769e-12),
    18: (-1.0033, -1.0522e-01, 2.8532e-02, -6.3526e-03, 1.053e-03, -1.2285e-04, 9.5584e-06, -4.6428e-07, 1.2622e-08, -1.4603e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971609B2/embodiment-1")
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
