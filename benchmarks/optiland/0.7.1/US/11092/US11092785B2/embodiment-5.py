"""US11092785B2/embodiment-5: miniature camera lens, 5 elements, 3.63 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.63 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.305, None),  # 1: stop
    (1.311, 0.585, (1.545, 56.1)),
    (5.908, 0.079, None),
    (70.876, 0.23, (1.669, 19.5)),
    (5.033, 0.159, None),  # 5
    (INF, 0.152, None),
    (-17.787, 0.366, (1.566, 37.4)),
    (-10.327, 0.454, None),
    (3.551, 0.349, (1.566, 37.4)),
    (4.819, 0.284, None),  # 10
    (2.921, 0.672, (1.534, 55.9)),
    (1.427, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.14248, -2.4358e-02, 5.5473e-02, -2.6949e-01, 5.81e-01, -9.5771e-01, 8.5876e-01, -3.7769e-01, 0.0, 0.0),
    3: (0.88224, -1.4208e-01, -1.2432e-01, 1.3492e+00, -4.274e+00, 6.984e+00, -5.9932e+00, 2.0643e+00, 0.0, 0.0),
    4: (-81.242, -1.3433e-01, 1.8094e-01, 1.3492e+00, -5.472e+00, 1.0109e+01, -9.3181e+00, 3.4171e+00, 0.0, 0.0),
    5: (-14.52, -7.8559e-03, 3.8264e-01, -1.9596e-01, 4.4371e-01, -1.7608e+00, 3.2825e+00, -1.8451e+00, 0.0, 0.0),
    7: (96.644, -2.5553e-01, 1.612e-01, -1.1151e+00, 4.8619e+00, -1.1621e+01, 1.3596e+01, -5.9068e+00, 0.0, 0.0),
    8: (21.16, -1.7396e-01, -6.0233e-01, 3.2745e+00, -1.0019e+01, 1.8713e+01, -2.1358e+01, 1.4216e+01, -4.7717e+00, 5.4665e-01),
    9: (-18.476, 1.7111e-02, -3.0874e-01, 6.8225e-01, -1.117e+00, 1.0945e+00, -7.092e-01, 3.0492e-01, -7.5719e-02, 7.9374e-03),
    10: (-99.0, -4.9785e-02, -6.8494e-02, 2.6411e-01, -4.2627e-01, 3.3478e-01, -1.4277e-01, 3.4124e-02, -4.3141e-03, 2.2501e-04),
    11: (-1.9783, -4.9116e-01, 2.8466e-01, -7.5809e-02, 1.0196e-02, -8.6238e-04, 1.763e-04, -4.1749e-05, 4.565e-06, -1.8224e-07),
    12: (-1.0, -3.7752e-01, 2.6761e-01, -1.5243e-01, 6.0005e-02, -1.5272e-02, 2.3902e-03, -2.146e-04, 9.5999e-06, -1.4451e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092785B2/embodiment-5")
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
