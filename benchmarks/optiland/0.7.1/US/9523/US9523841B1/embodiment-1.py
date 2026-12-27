"""US9523841B1/embodiment-1: miniature camera lens, 8 elements, 5.38 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.38 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.963, 0.3, (1.639, 23.5)),  # 1
    (8.918, 0.541, None),
    (INF, -0.418, None),  # 3: stop
    (2.6, 0.826, (1.544, 55.9)),
    (-82.275, 0.085, None),  # 5
    (3.639, 0.25, (1.639, 23.5)),
    (2.366, 0.489, None),
    (14.087, 0.46, (1.544, 55.9)),
    (12.104, 0.194, None),
    (9.63, 0.498, (1.544, 55.9)),  # 10
    (-26.566, 0.227, None),
    (-3.441, 0.3, (1.639, 23.5)),
    (-5.426, 0.158, None),
    (2.922, 0.761, (1.544, 55.9)),
    (5.447, 0.6, None),  # 15
    (5.483, 0.904, (1.53, 55.8)),
    (2.119, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.225, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.000000035953, -3.867e-03, -4.4128e-03, 5.8119e-03, -3.0365e-03, 8.4197e-04, -1.3055e-04, 8.9849e-06),
    2: (-0.0000000011485, -4.7098e-03, -7.0466e-03, 1.2794e-02, -7.9666e-03, 2.6532e-03, -5.0003e-04, 4.1833e-05),
    4: (0.06399, -2.6379e-03, -1.7924e-03, 3.2548e-03, -1.1513e-03, 2.2455e-04, -2.8077e-05, 0.0),
    5: (89.709, -3.4701e-02, 3.8498e-02, -2.3851e-02, 9.0654e-03, -1.7388e-03, 8.9087e-05, 0.0),
    6: (-19.293, -4.1683e-02, 4.814e-02, -2.558e-02, 7.6022e-03, -1.4856e-03, 1.1375e-04, 0.0),
    7: (-12.082, 4.0352e-02, -2.4297e-02, 2.3854e-02, -1.2011e-02, 2.7355e-03, -1.9952e-04, 0.0),
    8: (-90.0, -7.6064e-03, -1.7187e-03, 1.3999e-03, -8.4247e-04, 2.4084e-04, -5.518e-05, 0.0),
    9: (-86.566, -1.0595e-02, -4.5402e-03, -1.3714e-04, -2.2027e-04, -1.4238e-04, 0.0, 0.0),
    10: (-88.998, -9.8981e-03, -3.9092e-03, -8.2144e-04, -1.2447e-05, -8.5031e-06, 0.0, 0.0),
    11: (90.0, -4.579e-02, 1.5441e-02, -5.2708e-03, -2.4647e-03, 2.696e-03, -7.631e-04, 7.1821e-05),
    12: (0.75382, -1.1355e-02, 2.9125e-02, -2.081e-02, 8.2603e-03, -1.5354e-03, 8.0269e-05, 0.0),
    13: (-3.6587, -2.9572e-02, 1.7968e-02, -7.5162e-03, 2.4541e-03, -4.7615e-04, 3.7487e-05, 0.0),
    14: (-6.2967, -5.5453e-03, -5.2382e-03, -3.459e-04, 6.6278e-05, -1.7729e-05, 3.7807e-06, 0.0),
    15: (-32.987, 2.977e-02, -1.3832e-02, 2.1223e-03, -1.6047e-04, 8.1785e-06, -4.3265e-07, 1.413e-08),
    16: (-0.17763, -9.1756e-02, 1.7425e-02, -1.1433e-03, -3.4758e-05, 9.2161e-06, -4.8622e-07, 8.6531e-09),
    17: (-1.4446, -7.8738e-02, 2.0511e-02, -3.9552e-03, 4.8899e-04, -3.6173e-05, 1.449e-06, -2.4047e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9523841B1/embodiment-1")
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
