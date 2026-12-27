"""US9706093B2/embodiment-7: miniature camera lens, 7 elements, 3.51 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.51 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.201, 0.47, (1.544, 55.9)),  # 1
    (5.534, 0.077, None),
    (INF, -0.017, None),  # 3: stop
    (2.312, 0.341, (1.544, 55.9)),
    (2.529, 0.229, None),  # 5
    (15.572, 0.501, (1.544, 55.9)),
    (-2.308, 0.05, None),
    (-1.991, 0.425, (1.639, 23.5)),
    (-2.787, 0.069, None),
    (-1.12, 0.3, (1.639, 23.5)),  # 10
    (-1.992, 0.05, None),
    (1.794, 0.72, (1.544, 55.9)),
    (121.752, 0.58, None),
    (-8.838, 0.4, (1.544, 55.9)),
    (1.989, 0.31, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.195, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.26138, 8.1081e-03, 3.005e-02, -3.5734e-02, 7.6055e-02, -1.7011e-02, -4.9322e-02, 4.269e-02),
    2: (-20.537, -8.105e-02, 3.3025e-01, -3.5845e-01, 2.4175e-01, 3.5173e-02, -4.7817e-02, 5.5762e-02),
    4: (-4.7803, -1.5997e-01, 3.4966e-01, -6.2036e-01, 8.4893e-01, -9.2063e-01, 5.8447e-01, -1.951e-01),
    5: (-4.7705, -1.3501e-01, -8.8107e-02, 8.5801e-02, -3.8375e-01, 3.6112e-01, -1.9399e-01, 5.5798e-02),
    6: (-1.0, -1.2599e-01, -1.0028e-01, -7.4847e-02, -3.6298e-02, -7.3642e-02, 7.0546e-02, 1.1109e-01),
    7: (2.3826, -2.1867e-01, -9.0637e-03, 1.3529e-02, 5.3081e-02, 2.2363e-02, -1.6846e-02, 1.1981e-03),
    8: (2.1967, -2.3898e-01, 3.9903e-02, 8.3262e-02, 2.8975e-02, 2.3308e-02, 1.8296e-02, -2.1303e-02),
    9: (0.1, -5.6902e-02, 7.8166e-02, -1.4459e-01, 2.4076e-01, -2.3324e-01, 1.2205e-01, -2.4198e-02),
    10: (-5.7792, 1.284e-01, 9.9593e-03, -1.1907e-02, -1.0814e-02, 2.4497e-03, 3.7424e-03, -1.8079e-03),
    11: (-1.7394, 1.0842e-01, 8.3228e-03, 1.1317e-02, -9.867e-03, -1.2972e-03, 8.2692e-04, 0.0),
    12: (-14.625, 1.1432e-02, -4.3054e-02, 1.8657e-02, 1.3287e-03, -9.176e-03, 4.544e-03, -7.7703e-04),
    13: (10.0, 1.0655e-01, -1.4661e-01, 1.0308e-01, -4.6724e-02, 1.2782e-02, -1.9542e-03, 1.2654e-04),
    14: (9.9847, -8.1518e-02, -3.5435e-02, 1.5124e-02, 1.4995e-02, -1.0281e-02, 2.3332e-03, -1.8882e-04),
    15: (-3.0381, -1.1986e-01, 4.5316e-02, -1.572e-02, 4.0575e-03, -7.108e-04, 7.5489e-05, -3.5905e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9706093B2/embodiment-7")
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
