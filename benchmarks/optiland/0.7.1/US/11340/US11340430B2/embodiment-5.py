"""US11340430B2/embodiment-5: miniature camera lens, 10 elements, 6.48 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.48 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.528, None),  # 1: stop
    (3.231, 0.333, (1.553, 47.4)),
    (3.69, 0.051, None),
    (3.654, 0.938, (1.544, 55.9)),
    (72.56, 0.03, None),  # 5
    (38.009, 0.301, (1.62, 22.1)),
    (7.87, 0.191, None),
    (INF, 0.237, None),
    (23.519, 0.322, (1.652, 19.1)),
    (14.0, 0.052, None),  # 10
    (-282.183, 0.648, (1.544, 55.9)),
    (-10.055, 0.069, None),
    (-8.27, 0.323, (1.548, 49.5)),
    (-19.189, 0.04, None),
    (22.28, 0.55, (1.544, 55.9)),  # 15
    (-28.759, 0.506, None),
    (95.919, 0.449, (1.565, 34)),
    (11.716, 0.077, None),
    (2.605, 0.651, (1.544, 55.9)),
    (4.787, 1.458, None),  # 20
    (-8.922, 0.5, (1.544, 55.9)),
    (5.331, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.156, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -9.6148e-04, -5.2582e-04, 3.2245e-04, -1.2429e-04, 1.2713e-06, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 1.1e-03, -5.125e-04, 7.7047e-04, -8.6841e-05, -2.9282e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-0.55599, 3.9311e-03, -1.161e-03, 1.4692e-03, -4.6584e-04, 1.1133e-04, -1.4341e-05, 5.5094e-07, 0.0, 0.0),
    5: (-94.677, -1.6633e-02, 9.9845e-03, 2.3866e-03, -5.6708e-03, 2.8163e-03, -5.8923e-04, 4.6298e-05, 0.0, 0.0),
    6: (99.0, -1.7503e-02, 1.1403e-02, 4.962e-03, -8.7207e-03, 4.2997e-03, -9.3874e-04, 7.8904e-05, 0.0, 0.0),
    7: (5.8, -1.0666e-02, 4.5602e-03, -1.0141e-03, -6.3281e-04, 2.9375e-04, -2.6889e-05, 0.0, 0.0, 0.0),
    9: (-93.436, -3.1433e-02, -1.4753e-03, 9.5486e-05, 6.9924e-04, -5.7856e-04, 2.493e-04, -3.7249e-05, 0.0, 0.0),
    10: (28.71, -7.9835e-03, -2.5874e-02, 3.1817e-02, -2.5395e-02, 1.2187e-02, -3.2588e-03, 4.5525e-04, -2.632e-05, 0.0),
    11: (99.0, 1.8965e-02, -2.9524e-02, 3.4658e-02, -2.8204e-02, 1.351e-02, -3.6461e-03, 5.1782e-04, -3.0237e-05, 0.0),
    12: (0.0, -1.0506e-03, -1.0634e-02, 2.3137e-02, -2.3435e-02, 1.3202e-02, -4.4254e-03, 8.8192e-04, -9.7019e-05, 4.5535e-06),
    13: (-12.23, 2.489e-04, -6.0502e-03, 1.5382e-02, -1.5221e-02, 7.3944e-03, -1.8603e-03, 2.0918e-04, -1.983e-06, -9.7698e-07),
    14: (34.648, 3.3679e-02, -6.317e-02, 5.1623e-02, -2.6277e-02, 7.6373e-03, -1.0832e-03, 1.6885e-05, 1.3495e-05, -1.1256e-06),
    15: (38.332, 2.3511e-02, -5.0265e-02, 3.0301e-02, -8.8556e-03, -3.6833e-04, 1.0002e-03, -2.7007e-04, 3.0704e-05, -1.316e-06),
    16: (-1.0, -2.542e-03, -6.6426e-03, -1.155e-03, 3.3808e-03, -1.9736e-03, 5.8231e-04, -9.325e-05, 7.6953e-06, -2.5623e-07),
    17: (91.532, 3.7359e-02, -2.4266e-02, 3.8397e-03, 1.2409e-03, -8.49e-04, 2.1396e-04, -2.8686e-05, 2.0061e-06, -5.7137e-08),
    18: (-7.7786, 1.827e-02, -2.2166e-02, 8.2314e-03, -1.94e-03, 2.9045e-04, -2.6351e-05, 1.3693e-06, -3.6185e-08, 3.4851e-10),
    19: (-1.1031, -3.178e-02, -2.8956e-03, 2.2804e-03, -5.3913e-04, 6.4959e-05, -4.1826e-06, 1.3726e-07, -1.7912e-09, -8.8137e-13),
    20: (-9.8973, 4.5688e-03, -9.8562e-03, 3.1152e-03, -5.6029e-04, 6.2557e-05, -4.3832e-06, 1.8783e-07, -4.504e-09, 4.634e-11),
    21: (1.3192, -3.3054e-02, -5.1413e-04, 1.0738e-03, -1.4471e-04, 9.2679e-06, -3.1459e-07, 4.8493e-09, 5.5135e-14, -6.3217e-13),
    22: (-0.59689, -2.4788e-02, 1.4625e-03, 1.2944e-04, -3.209e-05, 2.8216e-06, -1.4001e-07, 4.0932e-09, -6.5465e-11, 4.4173e-13),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 9,
    5: 11,
    6: 13,
    7: 15,
    8: 17,
    9: 19,
    10: 21,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-5")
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
