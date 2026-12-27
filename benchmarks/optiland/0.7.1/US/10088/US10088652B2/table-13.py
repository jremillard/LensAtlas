"""US10088652B2/table-13: miniature camera lens, 5 elements, 2.54 mm, f/2.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 3
EPD = 2.54 / 2.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.544, 0.19, (1.547, 56)),  # 1
    (1.434, 0.048, None),
    (1.526, 0.347, (1.547, 56)),  # 3: stop
    (-6.179, 0.042, None),
    (8.42, 0.275, (1.658, 21.5)),  # 5
    (2.532, 0.491, None),
    (-2.238, 0.528, (1.547, 56)),
    (-0.889, 0.134, None),
    (1.838, 0.463, (1.538, 56)),
    (0.731, 0.418, None),  # 10
    (INF, 0.11, (1.519, 64.2)),
    (INF, 0.411, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-8.108, 2.48e-02, 1.14e-01, -8.245e-01, 1.722e+00, -1.183e+00, 4.579e-01, -9.526e-01, -3.64e-01, 1.155e-08),
    2: (-14.38, -2.415e-01, 6.029e-01, -1.191e+00, 3.792e+00, -7.245e+00, 1.063e+01, -4.112e+00, -1.828e-01, 0.0),
    3: (-17.81, -1.073e-01, 2.316e-01, -4.901e-01, 1.535e+00, -7.638e+00, 1.572e+01, -7.372e+00, -1.319e-01, 0.0),
    4: (-27.45, -2.034e-01, 4.837e-01, -6.133e+00, 2.033e+01, -3.178e+01, 2.604e+01, -1.074e+01, 1.787e-01, 0.0),
    5: (95.28, -5.836e-02, 4.141e-01, -6.66e+00, 2.298e+01, -3.415e+01, 2.864e+01, -1.394e+01, -1.106e-01, 0.0),
    6: (4.653, 9.485e-02, -2.672e-01, -5.952e-01, 1.462e+00, 1.949e+00, -5.892e+00, 3.536e+00, 2.419e-02, 0.0),
    7: (2.455, 1.758e-01, -5.97e-01, 9.888e-01, -8.136e-01, 6.84e-02, -2.42e-02, 1.511e-01, 3.301e-01, -4.377e-01),
    8: (-0.4818, 2.256e-01, -2.677e-01, 3.292e-01, -8.714e-02, -5.897e-02, 5.463e-02, 3.848e-02, 8.691e-03, -2.791e-02),
    9: (-6.073, -4.663e-01, 4.009e-01, -2.141e-01, 8.811e-02, -2.492e-02, 3.718e-03, -1.385e-04, -8.579e-06, -1.794e-06),
    10: (-4.147, -2.074e-01, 1.47e-01, -7.329e-02, 2.285e-02, -4.507e-03, 5.826e-04, -4.204e-05, -1.015e-06, 3.881e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10088652B2/table-13")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
