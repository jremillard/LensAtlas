"""US8605368B2/embodiment-1: miniature camera lens, 5 elements, 2.89 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.89 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.156, None),  # 1: stop
    (1.09944, 0.417, (1.544, 55.9)),
    (-82.3723, 0.078, None),
    (-3.1928, 0.22, (1.64, 23.3)),
    (-93.8086, 0.285, None),  # 5
    (-6.7366, 0.24, (1.64, 23.3)),
    (-89.1266, 0.179, None),
    (-2.24761, 0.55, (1.544, 55.9)),
    (-0.72003, 0.326, None),
    (-2.87097, 0.26, (1.544, 55.9)),  # 10
    (1.17292, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.294, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.29714, 4.74951e-01, -5.22347e-01, 7.25655e-01, -8.64537e-01, -5.19251e-01, -3.31404e-01),
    3: (-50.0, -3.58637e-02, 2.77005e-02, -7.23864e-01, 8.35565e-01, -3.04364e+00, 2.22908e+00),
    4: (-47.758, 2.22029e-02, 1.69071e-01, 5.8716e-02, -3.442e+00, 7.91997e+00, -4.23425e+00),
    5: (-50.0, 2.10591e-01, -9.60221e-02, 4.85417e-01, -2.07191e+00, 2.84703e+00, 5.61982e-01),
    6: (-1.0, -4.93498e-01, -3.57726e-01, 1.20436e+00, -2.01455e+00, 3.66405e-01, 1.92064e-07),
    7: (-1.0, -3.25479e-01, -1.26064e-01, 4.66071e-01, -2.50141e-01, 4.35525e-01, 1.93913e-07),
    8: (1.83907, 6.93226e-02, 1.80204e-01, -8.04686e-01, 1.50609e+00, -1.11814e+00, 2.46406e-01),
    9: (-3.23518, -1.8132e-01, 4.34202e-01, -4.30447e-01, 3.1717e-01, -1.24884e-01, 7.94185e-03),
    10: (-39.2286, -4.7767e-02, -4.84966e-02, 4.15799e-02, -5.18292e-03, -1.81528e-03, 3.62972e-04),
    11: (-10.8876, -1.01866e-01, 4.09869e-02, -1.98127e-02, 6.76715e-03, -1.58712e-03, 1.79077e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605368B2/embodiment-1")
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
