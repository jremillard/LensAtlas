"""US10101563B1/embodiment-2: miniature camera lens, 5 elements, 6.54 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 6.54 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.611, None),  # 1
    (INF, -0.611, None),  # 2: stop
    (1.567, 1.001, (1.544, 56)),
    (-229.413, 0.055, None),
    (7.291, 0.273, (1.65, 21.4)),  # 5
    (2.106, 0.412, None),
    (17.396, 0.273, (1.544, 56)),
    (7.03, 1.52, None),
    (-7.614, 0.327, (1.544, 56)),
    (5.003, 0.049, None),  # 10
    (10.837, 0.64, (1.65, 21.4)),
    (-18.25, 0.988, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.13, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.24773, 7.76e-03, -1.392e-03, 8.433e-03, -6.518e-03, 2.181e-03),
    4: (-121.81, 1.8827e-02, 3.5652e-02, -6.5454e-02, 5.2708e-02, -1.5311e-02),
    5: (31.644, -3.0864e-02, 1.072e-01, -1.3589e-01, 1.1564e-01, -4.2084e-02),
    6: (0.47509, -1.9836e-02, 1.506e-01, -9.2884e-02, 1.4844e-01, -6.651e-03),
    7: (58.732, 3.1381e-02, 7.992e-02, -1.2464e-02, 5.2166e-02, -2.0777e-02),
    8: (-192.67, 1.3525e-01, -4.8212e-02, 1.4924e-01, -1.3116e-01, 6.298e-02),
    9: (5.5088, -1.0722e-01, 7.521e-03, -4.647e-03, 3.787e-03, -3.09e-04),
    10: (-16.54, -8.5724e-02, 2.188e-03, 4.217e-03, -1.326e-03, 1e-04),
    11: (13.44, -4.693e-02, 2.7003e-02, -7.33e-03, 9.08e-04, -4.7e-05),
    12: (-200.0, -5.3278e-02, 3.0552e-02, -7.285e-03, 7.78e-04, -3.3e-05),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10101563B1/embodiment-2")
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
