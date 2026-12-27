"""US11493735B2/example-12: miniature camera lens, 9 elements, 5.9 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.9 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.633, 0.635, (1.5443, 55.9)),  # 1
    (43.877, 0.039, None),  # 2: stop
    (4.164, 0.279, (1.6707, 19.2)),
    (2.723, 0.426, None),
    (14.11, 0.542, (1.5443, 55.9)),  # 5
    (-11.781, 0.136, None),
    (-8.613, 0.372, (1.5443, 55.9)),
    (-10.381, 0.205, None),
    (-13.966, 0.277, (1.5443, 55.9)),
    (-19.128, 0.05, None),  # 10
    (-16.929, 0.329, (1.5443, 55.9)),
    (-4.926, 0.077, None),
    (-3.88, 0.277, (1.6707, 19.2)),
    (-4.232, 0.192, None),
    (-13.516, 0.872, (1.5443, 55.9)),  # 15
    (-21.178, 0.55, None),
    (61.56, 0.779, (1.5443, 55.9)),
    (2.543, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.516, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.02946, -2.512e-03, -1.617e-03, 1.167e-03, -1.041e-03, 3.203e-04, 6.004e-05, -3.74e-05),
    2: (0.0, -2.028e-02, 2.757e-02, -1.937e-02, 6.622e-03, -6.392e-04, 3.253e-05, -7.166e-05),
    3: (-5.839, -3.568e-02, 3.169e-02, -2.265e-02, 6.799e-03, 2.73e-03, -2.128e-03, 2.832e-04),
    4: (-9.739, 2.795e-02, -2.78e-02, 1.884e-02, -8.646e-03, 3.044e-03, 8.304e-04, -4.739e-04),
    5: (0.0, -4.957e-03, -1.202e-02, 1.036e-02, -1.004e-02, 4.629e-03, 5.184e-04, -3.287e-04),
    6: (0.0, -3.245e-02, -2.18e-02, -7.173e-04, 2.595e-03, 3.077e-04, 2.804e-04, -8.17e-05),
    7: (0.0, -4.344e-02, -1.943e-02, 2.783e-03, 1.116e-03, 2.248e-03, 9.655e-04, -6.22e-04),
    8: (0.0, -2.862e-02, -1.761e-02, 2.154e-03, 4.278e-03, 5.276e-04, -5.089e-04, 3.735e-05),
    9: (0.0, 8.762e-03, -3.728e-02, 2.242e-03, -9.532e-04, 1.16e-04, 4.221e-04, -1.121e-04),
    10: (0.0, -4.407e-02, -1.475e-02, -1.008e-03, 1.805e-03, -7.965e-05, -1.997e-04, 1.102e-04),
    11: (0.0, -8.003e-02, -6.024e-03, 8.002e-03, 5.829e-04, 2.441e-05, 4.513e-05, -5.42e-05),
    12: (0.0, -1.199e-02, 2.157e-03, -1.756e-03, 5.635e-04, 1.567e-04, 5.519e-06, -1.799e-05),
    13: (1.521, -2.787e-02, 3.081e-02, -1.581e-02, 5.28e-03, -1.003e-03, 9.864e-05, -2.56e-06),
    14: (-10.06, -3.543e-02, 2.248e-02, -1.104e-02, 3.566e-03, -5.368e-04, 2.225e-05, 1.494e-06),
    15: (0.5888, 2.452e-02, -1.207e-02, -5.697e-04, 2.752e-04, -8e-05, 3.771e-05, -4.495e-06),
    16: (0.0, 1.452e-02, -3.45e-03, -6.445e-04, 1.962e-04, -1.335e-05, -6.364e-09, 2.063e-08),
    17: (9.633, -7.812e-02, 1.773e-02, -2.245e-03, 2.145e-04, -1.501e-05, 6.39e-07, -1.272e-08),
    18: (-4.676, -5.174e-02, 1.439e-02, -2.864e-03, 3.578e-04, -2.619e-05, 1.026e-06, -1.664e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493735B2/example-12")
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
