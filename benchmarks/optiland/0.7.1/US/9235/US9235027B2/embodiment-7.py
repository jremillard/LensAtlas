"""US9235027B2/embodiment-7: miniature camera lens, 6 elements, 3.8 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.8 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.291, None),  # 1: stop
    (1.616, 0.55, (1.544, 55.9)),
    (7.649, 0.067, None),
    (2.772, 0.25, (1.64, 23.3)),
    (1.668, 0.461, None),  # 5
    (7.809, 0.529, (1.544, 55.9)),
    (-3.507, 0.302, None),
    (-0.827, 0.358, (1.64, 23.3)),
    (-1.262, 0.041, None),
    (1.658, 0.473, (1.544, 55.9)),  # 10
    (9.654, 0.426, None),
    (-3.352, 0.32, (1.535, 55.7)),
    (3.928, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.409, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0055943, 3.5013e-03, 2.859e-02, -4.8569e-02, 6.1069e-02, -2.4085e-02, -2.0081e-03, -7.2161e-04),
    3: (38.697, -1.4714e-01, 3.2662e-01, -3.8461e-01, 2.3175e-01, -8.4495e-02, 5.8276e-04, -2.5055e-12),
    4: (-35.152, -8.7427e-02, 1.8547e-01, -1.6093e-01, 2.6845e-02, -1.4517e-02, 7.9532e-04, 2.5328e-12),
    5: (-4.4929, -5.1879e-02, 1.9665e-01, -1.3097e-01, 2.107e-02, 1.6532e-02, 1.0536e-03, -2.4416e-12),
    6: (9.3059, -6.657e-02, 3.8801e-02, -8.7581e-02, 8.8762e-02, -3.825e-02, 3.0155e-02, -1.3338e-02),
    7: (4.4692, -2.4916e-02, 5.5848e-02, -1.2462e-01, 1.4026e-01, -6.7935e-02, 1.5111e-02, 0.0),
    8: (-3.3321, -6.5614e-03, 3.1351e-02, 1.2693e-02, -6.2387e-03, -6.8004e-04, -1.3015e-03, -1.9784e-12),
    9: (-0.96014, 9.4395e-02, -2.1274e-02, 2.3279e-02, -5.9469e-03, -3.0378e-04, 3.4636e-05, 0.0),
    10: (-11.431, 3.5907e-02, -6.5872e-02, 2.5934e-02, -1.2987e-02, 3.4613e-03, -1.3197e-04, -3.7644e-05),
    11: (-5.1531, 9.1006e-02, -7.6079e-02, 1.8706e-02, -2.664e-03, 2.8876e-04, -3.2701e-05, 3.1002e-06),
    12: (0.26634, -5.2779e-03, 2.2766e-03, 1.3013e-03, -1.662e-04, -1.7372e-06, 5.6165e-07, 0.0),
    13: (0.74718, -1.2031e-01, 6.4678e-02, -3.4778e-02, 1.1895e-02, -2.3095e-03, 2.3505e-04, -9.7414e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235027B2/embodiment-7")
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
