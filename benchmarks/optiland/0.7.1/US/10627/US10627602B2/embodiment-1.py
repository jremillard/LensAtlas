"""US10627602B2/embodiment-1: miniature camera lens, 6 elements, 3.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.93 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.249, None),  # 1: stop
    (1.59, 0.451, (1.544, 55.9)),
    (4.05, 0.061, None),
    (2.31, 0.256, (1.66, 20.4)),
    (1.777, 0.372, None),  # 5
    (-75.679, 0.679, (1.544, 55.9)),
    (-3.354, 0.566, None),
    (-2.478, 0.32, (1.639, 23.5)),
    (-2.299, 0.05, None),
    (3.203, 0.351, (1.544, 55.9)),  # 10
    (2.905, 0.285, None),
    (2.762, 0.375, (1.695, 19.1)),
    (1.461, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.429, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36985, 1.5518e-02, 9.4898e-03, -9.1838e-03, 1.0156e-02, -6.3988e-03, 5.0121e-03, 0.0),
    3: (-70.417, -8.6924e-02, 1.59e-01, -1.146e-01, 1.8076e-02, 2.766e-02, -2.034e-02, 0.0),
    4: (-6.4203, -2.2418e-01, 3.5271e-01, -2.6918e-01, 7.3291e-02, 2.7574e-02, -1.9617e-02, 0.0),
    5: (-0.8887, -9.7982e-02, 1.5253e-01, -2.6e-02, -6.6183e-02, 6.531e-02, -1.1469e-02, 0.0),
    6: (-90.0, -7.1819e-02, 1.5708e-01, -7.7448e-01, 2.0361e+00, -2.9338e+00, 2.1937e+00, -6.6227e-01),
    7: (1.867, -4.0208e-02, -3.3222e-02, 8.6355e-02, -1.4856e-01, 1.3931e-01, -6.8554e-02, 1.4863e-02),
    8: (-16.324, -1.1116e-01, 9.4946e-02, -9.5316e-02, 6.5315e-02, -2.8197e-02, 5.2948e-03, -2.1561e-04),
    9: (-8.1032, -1.4624e-01, 1.345e-01, -7.8816e-02, 2.935e-02, -5.7691e-03, 4.6114e-04, 0.0),
    10: (-0.66228, -1.2502e-01, 1.8405e-02, -3.4235e-02, 2.6602e-02, -7.9202e-03, 1.0618e-03, -5.4542e-05),
    11: (-1.5063, 1.7392e-02, -9.8366e-02, 6.1879e-02, -2.1557e-02, 4.1566e-03, -4.0478e-04, 1.5382e-05),
    12: (-2.1973, -2.735e-01, 1.7782e-01, -7.2056e-02, 1.7062e-02, -2.3123e-03, 1.6819e-04, -5.0763e-06),
    13: (-6.9958, -1.4318e-01, 7.5055e-02, -2.8229e-02, 7.0062e-03, -1.0588e-03, 8.662e-05, -2.9046e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627602B2/embodiment-1")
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
