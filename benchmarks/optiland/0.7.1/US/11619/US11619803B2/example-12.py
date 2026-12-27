"""US11619803B2/example-12: miniature camera lens, 9 elements, 5.86 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.86 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.332, 0.834, (1.5443, 55.9)),  # 1: stop
    (21.277, 0.032, None),
    (4.97, 0.24, (1.6707, 19.2)),
    (3.322, 0.335, None),
    (-22.365, 0.32, (1.6707, 19.2)),  # 5
    (-45.408, 0.22, None),
    (30.294, 0.443, (1.5443, 55.9)),
    (-17.965, 0.067, None),
    (-36.155, 0.298, (1.5443, 55.9)),
    (-106.845, 0.231, None),  # 10
    (-12.368, 0.675, (1.5443, 55.9)),
    (-16.297, 0.165, None),
    (-3.274, 0.27, (1.6707, 19.2)),
    (-2.428, 0.168, None),
    (7.661, 0.547, (1.5443, 55.9)),  # 15
    (6.55, 0.692, None),
    (50.183, 0.492, (1.5443, 55.9)),
    (2.483, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.481, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.28, 1.359e-03, 5.994e-04, -2.405e-03, 2.151e-03, -1.316e-03, 3.865e-04, -5.565e-05),
    2: (0.0, -4.211e-02, 5.699e-02, -5.942e-02, 4.369e-02, -2.071e-02, 5.444e-03, -6.036e-04),
    3: (-6.873, -3.935e-02, 2.681e-02, -1.435e-02, 8.818e-03, -4.466e-03, 1.35e-03, -1.531e-04),
    4: (-9.388, 1.982e-02, -3.654e-02, 3.762e-02, -3.135e-02, 1.677e-02, -4.867e-03, 6.25e-04),
    5: (0.0, 1.648e-02, -7.727e-03, -3.725e-03, 2.866e-03, 5.438e-03, -3.987e-03, 6.621e-04),
    6: (0.0, 1.39e-02, -2.129e-03, 4.734e-03, -6.634e-03, 1.213e-02, -4.789e-03, 2.67e-04),
    7: (0.0, -4.691e-02, 3.043e-02, -5.078e-02, 3.734e-02, -1.655e-02, 6.494e-03, -1.497e-03),
    8: (0.0, -2.127e-02, -2.184e-02, -1.719e-02, 1.256e-02, 1.585e-04, -1.463e-03, 1.025e-04),
    9: (0.0, 3.848e-02, -7.85e-02, 2.359e-02, -1.208e-03, 3.756e-04, -5.813e-04, -6.583e-05),
    10: (0.0, 1.701e-02, -4.777e-02, 8.332e-03, 1.016e-03, 1.642e-04, -5.9e-04, 1.561e-04),
    11: (0.0, -3.564e-02, 4.091e-03, -1.37e-02, 1.939e-04, 1.363e-03, 3.862e-04, -1.394e-04),
    12: (0.0, -8.897e-02, 4.27e-02, -1.185e-02, -6.043e-04, 1.413e-03, -3.496e-04, 2.876e-05),
    13: (0.1714, -5.703e-02, 3.376e-02, -9.804e-03, 2.774e-03, -5.119e-04, 4.893e-05, -2.273e-06),
    14: (-3.38, -1.463e-02, 2.625e-03, -2.288e-03, 1.788e-03, -3.565e-04, 1.897e-05, 3.161e-07),
    15: (0.0, 2.595e-03, -1.325e-02, 3.64e-03, -7.46e-04, 5.799e-05, 5.211e-06, -7.371e-07),
    16: (0.0, 5.465e-03, -4.187e-03, 2.416e-04, 7.806e-05, -1.498e-05, 9.966e-07, -2.389e-08),
    17: (0.0, -6.553e-02, 1.742e-02, -1.968e-03, 8.482e-05, 1.574e-06, -2.448e-07, 5.601e-09),
    18: (-8.42, -3.936e-02, 9.918e-03, -1.856e-03, 2.171e-04, -1.523e-05, 5.9e-07, -9.628e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11619803B2/example-12")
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
