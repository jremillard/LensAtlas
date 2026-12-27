"""US10539804B2/embodiment-3: miniature camera lens, 5 elements, 3.62 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.62 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.334, None),  # 1: stop
    (1.414, 0.589, (1.545, 56)),
    (5.584, 0.06, None),
    (6.584, 0.239, (1.669, 19.5)),
    (3.082, 0.188, None),  # 5
    (INF, 0.145, None),
    (61.926, 0.51, (1.544, 56)),
    (-39.832, 0.364, None),
    (-17.354, 0.567, (1.544, 56)),
    (-1.122, 0.244, None),  # 10
    (-3.377, 0.356, (1.534, 55.9)),
    (1.32, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.361, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0434, 3.2168e-02, 5.2179e-02, -7.2934e-02, -2.3907e-02, 1.4817e-01, -1.2662e-01, 0.0),
    3: (-6.9124, -2.682e-01, 4.1018e-01, -1.0431e-01, -5.4115e-01, 5.6947e-01, -1.9199e-01, 0.0),
    4: (7.4219, -3.4563e-01, 7.8306e-01, -5.018e-01, -4.1632e-01, 7.8159e-01, -3.1169e-01, 0.0),
    5: (7.0785, -1.55e-01, 3.924e-01, 5.3438e-02, -9.9651e-01, 1.282e+00, -4.2827e-01, 0.0),
    7: (-90.0, -1.5221e-01, -5.0688e-01, 2.8895e+00, -9.1924e+00, 1.6351e+01, -1.5687e+01, 6.3082e+00),
    8: (-79.774, -1.2898e-01, -2.3196e-01, 6.6284e-01, -1.4024e+00, 1.7221e+00, -1.1492e+00, 3.2541e-01),
    9: (30.077, 1.0375e-03, 8.7018e-03, -3.4047e-01, 5.9214e-01, -5.3338e-01, 2.3979e-01, -4.1504e-02),
    10: (-0.97347, 3.1597e-01, -3.7353e-01, 2.8623e-01, -1.1987e-01, 2.8612e-02, -3.8053e-03, 2.1493e-04),
    11: (0.26127, -8.9684e-02, -1.2952e-01, 2.0238e-01, -1.0233e-01, 2.6044e-02, -3.4084e-03, 1.8348e-04),
    12: (-8.3924, -1.4758e-01, 8.3479e-02, -3.4417e-02, 9.4688e-03, -1.6961e-03, 1.781e-04, -8.0743e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10539804B2/embodiment-3")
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
