"""US10306031B2/embodiment-6: miniature camera lens, 4 elements, 6.81 mm, f/2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.81 / 2.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.245, None),  # 1: stop
    (2.471, 1.383, (1.545, 56)),
    (-3.129, 0.067, None),
    (-1.938, 0.458, (1.584, 28.2)),
    (6.817, 0.242, None),  # 5
    (2.624, 1.263, (1.584, 28.2)),
    (14.968, 1.079, None),
    (-1.598, 0.35, (1.511, 56.8)),
    (-3.133, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.95, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9544, -5.4291e-03, -4.3583e-03, -5.9484e-03, 2.7408e-03, -1.5943e-03, 0.0, 0.0),
    3: (1.9502, 2.7683e-02, -2.458e-02, 1.6146e-03, 2.5221e-03, -6.657e-04, 0.0, 0.0),
    4: (-1.3014, 1.523e-01, -7.6709e-02, 2.9976e-02, -8.9084e-03, 1.7879e-03, 0.0, 0.0),
    5: (-89.801, 5.9341e-02, 4.0884e-02, -2.2847e-02, 1.1509e-02, -3.3948e-03, 0.0, 0.0),
    6: (0.37419, -1.0367e-01, 8.1082e-02, -2.9173e-02, 4.4676e-03, 3.137e-03, -1.3553e-03, 0.0),
    7: (-48.481, -1.3767e-02, 2.2875e-02, -2.632e-02, 3.368e-02, -1.8795e-02, 5.1013e-03, 0.0),
    8: (0.16313, 2.231e-04, -2.5263e-02, 6.1054e-02, -5.7598e-02, 4.108e-02, -1.7362e-02, 3.6188e-03),
    9: (0.14569, -1.0464e-02, -2.2952e-03, -1.8506e-03, 7.7556e-03, -5.8062e-03, 1.762e-03, -1.962e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10306031B2/embodiment-6")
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
