"""US11106011B2/embodiment-2: miniature camera lens, 7 elements, 6.07 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.07 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.102, 1.234, (1.545, 56)),  # 1
    (-12.164, 0.15, None),
    (-3.881, 0.2, (1.68, 18.4)),
    (-99.243, 0.346, None),
    (INF, -0.246, None),  # 5: stop
    (3.162, 0.291, (1.553, 43.1)),
    (3.417, 0.218, None),
    (6.401, 0.312, (1.669, 19.4)),
    (9.598, 0.982, None),
    (-73.037, 0.22, (1.669, 19.4)),  # 10
    (3.61, 0.085, None),
    (8.259, 0.58, (1.544, 56)),
    (2.771, 0.05, None),
    (2.336, 0.534, (1.66, 20.4)),
    (5.543, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.837, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2612, 1.2397e-02, -8.652e-06, 5.786e-04, -1.9526e-04, 7.6078e-06, 0.0, 0.0),
    2: (35.922, 8.228e-02, -5.3796e-02, 1.9921e-02, -3.8656e-03, 3.2028e-04, 0.0, 0.0),
    3: (-49.178, 2.393e-01, -2.0546e-01, 9.5266e-02, -2.2277e-02, 2.0755e-03, 0.0, 0.0),
    4: (90.0, 2.9672e-01, -1.5298e-01, -2.9699e-02, 6.5494e-02, -1.7053e-02, 0.0, 0.0),
    6: (-62.015, 1.6356e-01, -4.6231e-02, -8.3804e-02, 7.5777e-02, -1.4953e-02, -1.2857e-03, 0.0),
    7: (-32.088, 6.1535e-02, -2.9709e-04, -5.7981e-02, 4.0629e-02, -9.047e-03, 0.0, 0.0),
    8: (6.6362, 8.3082e-03, -4.251e-03, -4.1932e-03, -1.7947e-03, 8.3887e-04, 0.0, 0.0),
    9: (-43.525, -2.4943e-03, -3.7914e-03, -5.9827e-03, -1.0526e-03, 7.139e-05, 0.0, 0.0),
    10: (90.0, -2.9037e-01, 3.897e-01, -5.7975e-01, 3.8991e-01, -8.7469e-02, -6.3956e-02, 3.4165e-02),
    11: (-78.877, -3.3896e-01, 5.83e-01, -8.1288e-01, 6.6174e-01, -3.1189e-01, 7.6939e-02, -7.0655e-03),
    12: (-90.0, -2.9057e-01, 4.1739e-01, -4.8027e-01, 3.3537e-01, -1.2401e-01, 1.8285e-02, 0.0),
    13: (-47.915, -3.1947e-02, 1.3151e-02, -1.2673e-02, 4.1906e-03, -4.9106e-04, -1.0879e-06, 0.0),
    14: (-24.323, -8.7716e-02, 6.8277e-02, -3.7036e-02, 9.9832e-03, -9.6222e-04, -4.7387e-05, 9.9129e-06),
    15: (4.8454, -1.2466e-01, 6.0322e-02, -2.5477e-02, 7.7691e-03, -1.6514e-03, 2.2258e-04, -1.3953e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106011B2/embodiment-2")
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
