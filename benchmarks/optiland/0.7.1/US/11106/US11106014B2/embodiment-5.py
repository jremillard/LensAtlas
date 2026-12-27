"""US11106014B2/embodiment-5: miniature camera lens, 9 elements, 6.15 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.15 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.597, None),  # 1: stop
    (1.791, 0.751, (1.545, 56.1)),
    (9.127, 0.036, None),
    (9.24, 0.204, (1.679, 18.4)),
    (9.512, 0.037, None),  # 5
    (9.016, 0.329, (1.544, 56)),
    (-23.145, 0.031, None),
    (34.863, 0.197, (1.679, 18.4)),
    (4.456, 0.248, None),
    (3.393, 0.19, (1.582, 30.2)),  # 10
    (2.249, 0.248, None),
    (INF, 0.358, None),
    (33.766, 0.226, (1.679, 18.4)),
    (6.206, 0.07, None),
    (35.836, 0.28, (1.65, 21.5)),  # 15
    (-5.282, 0.578, None),
    (-4.117, 0.438, (1.566, 37.4)),
    (5.797, 0.203, None),
    (8.903, 0.684, (1.66, 20.4)),
    (-94.201, 0.3, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.428, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.24823, 2.3189e-04, -2.6614e-04, -2.2116e-03, 1.5434e-03, -9.6492e-04, 1.1489e-04, 0.0),
    3: (-4.8318, 1.2205e-04, -4.2302e-04, 9.154e-04, -1.0776e-03, 6.0239e-04, -1.2625e-04, 0.0),
    4: (3.7412, 6.0993e-04, -2.4813e-04, 1.0027e-03, -1.3764e-03, 8.2693e-04, -1.8365e-04, 0.0),
    5: (-5.2108, 6.2081e-05, -2.5397e-04, 5.0168e-04, -5.0562e-04, 2.3924e-04, -3.5302e-05, 0.0),
    6: (5.9952, -2.7708e-05, -1.8051e-04, 6.1016e-04, -6.7458e-04, 3.24e-04, -5.7007e-05, 0.0),
    7: (-14.944, 9.6422e-03, 6.7768e-03, -3.2582e-02, 3.2269e-02, -1.5372e-02, 2.9053e-03, 0.0),
    8: (-98.624, -1.4189e-02, 1.2972e-01, -1.618e-01, 1.4987e-01, -7.7274e-02, 1.6514e-02, 0.0),
    9: (-53.524, 1.9256e-02, 1.3003e-01, -8.2407e-02, 5.3176e-02, 1.6027e-02, -1.6294e-02, 0.0),
    10: (-0.38227, -1.9562e-01, 3.2254e-01, -2.2713e-01, 1.204e-01, -1.5898e-02, -2.3771e-03, 0.0),
    11: (2.8086, -1.9569e-01, 2.2475e-01, -1.6102e-01, 2.5667e-02, 2.8245e-02, -9.8985e-03, 0.0),
    13: (86.4, -2.6179e-01, 2.8221e-01, -8.1279e-01, 1.1891e+00, -1.2118e+00, 7.0215e-01, -1.6218e-01),
    14: (-13.773, -4.6343e-01, 6.4088e-01, -9.6327e-01, 1.0371e+00, -7.66e-01, 3.451e-01, -6.5397e-02),
    15: (-98.121, -2.893e-01, 4.7416e-01, -3.4872e-01, 1.5273e-01, -4.1194e-02, 6.3172e-03, -4.2356e-04),
    16: (-24.38, -3.1934e-02, 8.8148e-02, -4.4221e-02, 1.1591e-02, -2.0987e-03, 2.7752e-04, -2.0099e-05),
    17: (-32.955, -4.7342e-02, -2.2135e-02, 2.3209e-02, -6.3175e-03, 6.6606e-04, -7.1867e-06, -1.9715e-06),
    18: (-72.381, 4.3619e-03, -5.6445e-02, 3.3781e-02, -1.0747e-02, 1.8801e-03, -1.7925e-04, 8.0837e-06),
    19: (-90.193, -5.121e-02, 2.1146e-02, -3.4155e-02, 2.38e-02, -8.2641e-03, 1.4063e-03, -9.2557e-05),
    20: (46.069, -4.5886e-02, 7.4438e-03, -6.6637e-03, 3.8105e-03, -1.0709e-03, 1.4192e-04, -6.9909e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-5")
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
