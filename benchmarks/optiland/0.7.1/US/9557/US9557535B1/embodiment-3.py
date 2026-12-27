"""US9557535B1/embodiment-3: miniature camera lens, 5 elements, 2.76 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.76 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.537, 0.24, (1.544, 55.9)),  # 1
    (-11.005, 0.098, None),
    (INF, -0.046, None),  # 3: stop
    (2.419, 0.451, (1.544, 55.9)),
    (4.386, 0.278, None),  # 5
    (-17.632, 0.301, (1.639, 23.5)),
    (3.025, 0.086, None),
    (6.083, 1.089, (1.544, 55.9)),
    (-0.821, 0.282, None),
    (44.829, 0.355, (1.544, 55.9)),  # 10
    (0.826, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (6.1862, -3.0154e-02, 2.1252e-01, 2.4079e-01, -1.3773e+00, 2.1388e+00, -1.1471e+00, 0.0),
    2: (-83.984, 1.7649e-01, 4.8686e-01, -1.2494e+00, 1.8173e+00, -8.7316e-01, 0.0, 0.0),
    4: (-22.419, 3.3718e-01, 1.2687e-01, -1.5094e+00, 3.0783e+00, -2.445e+00, 0.0, 0.0),
    5: (-2.1326, -2.9827e-01, 1.9651e-01, -1.0484e+00, 1.4575e+00, -1.037e+00, 0.0, 0.0),
    6: (-12.459, -6.8439e-01, 5.6813e-01, -1.9559e+00, 2.863e+00, -1.0905e+00, 5.1145e-02, 0.0),
    7: (-67.666, -1.8669e-01, -1.7278e-01, 7.0708e-01, -7.7236e-01, 3.6501e-01, 0.0, 0.0),
    8: (26.595, -5.8747e-02, 2.106e-01, -7.5742e-01, 1.9033e+00, -2.5682e+00, 1.7195e+00, -4.6052e-01),
    9: (-4.5051, -3.3126e-01, 6.2861e-01, -8.2805e-01, 7.4788e-01, -3.2147e-01, 4.9417e-02, 1.7758e-03),
    10: (-34.022, -2.3558e-01, 4.0838e-02, 8.5739e-02, -1.0045e-01, 5.8485e-02, -1.6547e-02, 3.1531e-06),
    11: (-4.8889, -1.7051e-01, 1.0901e-01, -5.149e-02, 1.4614e-02, -2.2402e-03, 1.2787e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557535B1/embodiment-3")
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
