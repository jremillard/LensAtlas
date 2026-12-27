"""US8456758B1/embodiment-9: miniature camera lens, 5 elements, 3.28 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.28 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.205, None),  # 1: stop
    (1.13569, 0.497, (1.544, 55.9)),
    (-34.3835, 0.074, None),
    (-2.85496, 0.23, (1.64, 23.3)),
    (-73.8007, 0.327, None),  # 5
    (-5.5602, 0.278, (1.64, 23.3)),
    (-14.1374, 0.224, None),
    (-2.12979, 0.589, (1.544, 55.9)),
    (-0.88509, 0.417, None),
    (-4.0468, 0.294, (1.544, 55.9)),  # 10
    (1.48643, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.232, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.71618, 4.89303e-01, -5.75416e-01, 7.11509e-01, -1.0752e-01, -5.19252e-01, -3.31404e-01),
    3: (-1.0, -2.83195e-02, 1.68704e-01, -6.96165e-01, 1.2754e+00, -3.04364e+00, 2.22908e+00),
    4: (-29.3625, -7.91882e-03, 2.39929e-01, 3.19513e-01, -4.18495e+00, 7.91997e+00, -4.23425e+00),
    5: (-1.0, 1.40019e-01, -1.58898e-01, 8.8356e-01, -2.95859e+00, 2.84703e+00, 5.61982e-01),
    6: (-1.0, -4.91558e-01, -4.39247e-01, 6.27747e-01, -1.2178e+00, 3.66405e-01, 0.0),
    7: (-46.9415, -3.00205e-01, -1.6887e-01, 4.02245e-01, -2.3546e-01, 3.70499e-01, 0.0),
    8: (1.64064, 4.39347e-02, 1.91442e-01, -8.11899e-01, 1.47733e+00, -1.12877e+00, 2.90808e-01),
    9: (-3.54633, -2.02776e-01, 3.76216e-01, -4.30665e-01, 3.24432e-01, -1.19466e-01, 8.89852e-03),
    10: (-11.6602, -4.66138e-02, -5.16789e-02, 4.11455e-02, -5.25894e-03, -1.70488e-03, 4.03136e-04),
    11: (-10.3648, -1.0041e-01, 3.94261e-02, -1.93793e-02, 7.10674e-03, -1.54403e-03, 1.51501e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-9")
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
