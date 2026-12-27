"""US10852513B2/embodiment-3: miniature camera lens, 7 elements, 4.17 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.17 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.395, None),  # 1: stop
    (1.866, 0.704, (1.545, 56.1)),
    (8.104, 0.169, None),
    (-37.18, 0.2, (1.669, 19.5)),
    (15.781, 0.32, None),  # 5
    (INF, 0.632, (1.58, 56)),
    (-3.26, 0.246, None),
    (-2.304, 0.25, (1.669, 19.5)),
    (-4.001, 0.105, None),
    (-1.364, 0.267, (1.614, 26)),  # 10
    (-2.015, 0.02, None),
    (2.091, 0.663, (1.582, 30.2)),
    (19.09, 0.912, None),
    (-1.837, 0.223, (1.566, 37.4)),
    (-100.0, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.24721, 9.6003e-05, 1.8481e-02, -3.5054e-02, 3.0325e-02, -1.2195e-02, 0.0, 0.0, 0.0, 0.0),
    3: (19.566, -3.2501e-02, 1.2728e-03, -1.6547e-02, 8.3867e-03, -2.6702e-03, 0.0, 0.0, 0.0, 0.0),
    4: (90.0, -6.0304e-02, 5.6947e-02, -2.571e-02, 1.6237e-02, -1.2136e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, -4.0878e-02, 4.0273e-02, 1.0415e-02, -1.4678e-02, 1.0486e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -5.1674e-02, -9.9158e-02, 1.7015e-01, -2.5532e-01, 1.7866e-01, -5.0862e-02, 0.0, 0.0, 0.0),
    7: (3.1548, 2.2868e-02, -1.438e-01, 1.3674e-01, -9.8028e-02, 4.4037e-02, -9.2604e-03, 0.0, 0.0, 0.0),
    8: (1.6442, 1.2343e-01, -3.295e-01, 3.6947e-01, -1.7584e-01, 2.1737e-02, 5.1625e-03, 0.0, 0.0, 0.0),
    9: (5.3659, 5.7152e-03, -3.3209e-02, -1.4766e-01, 2.1681e-01, -1.0703e-01, 1.9003e-02, 0.0, 0.0, 0.0),
    10: (-4.7877, -1.3248e-02, 2.0373e-01, -4.9221e-01, 4.2038e-01, -1.5458e-01, 2.1099e-02, 0.0, 0.0, 0.0),
    11: (-0.63014, 2.2618e-02, 1.0605e-01, -1.3841e-01, 7.8974e-02, -2.0457e-02, 1.9729e-03, 0.0, 0.0, 0.0),
    12: (-16.992, 3.5199e-02, -4.8787e-02, 1.8518e-02, -5.0793e-03, 6.5993e-04, 1.9469e-05, -7.4083e-06, 0.0, 0.0),
    13: (44.062, 5.4769e-02, -4.0937e-02, 7.029e-03, 1.9851e-03, -1.515e-03, 3.9049e-04, -4.7498e-05, 2.2667e-06, 0.0),
    14: (-6.6103, 1.225e-02, -6.9335e-02, 3.9285e-02, -1.202e-02, 2.4401e-03, -3.2065e-04, 2.4069e-05, -7.7235e-07, 0.0),
    15: (-90.0, 6.4333e-02, -8.2126e-02, 4.3192e-02, -1.4629e-02, 3.2978e-03, -4.8081e-04, 4.3024e-05, -2.1315e-06, 4.4523e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852513B2/embodiment-3")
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
