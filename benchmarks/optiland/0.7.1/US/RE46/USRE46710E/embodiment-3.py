"""USRE46710E/embodiment-3: miniature camera lens, 7 elements, 3.24 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.24 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.89468, 0.338, (1.64, 23.3)),  # 1
    (2.55993, 0.216, None),
    (INF, -0.102, None),  # 3: stop
    (1.98576, 0.411, (1.544, 55.9)),
    (29.3376, 0.11, None),  # 5
    (4.4094, 0.24, (1.65, 21.4)),
    (2.84375, 0.217, None),
    (-35.3832, 0.476, (1.544, 55.9)),
    (-2.71894, 0.287, None),
    (-0.8143, 0.283, (1.65, 21.4)),  # 10
    (-1.29136, 0.03, None),
    (2.90041, 0.671, (1.544, 55.9)),
    (-1.33594, 0.175, None),
    (INF, 0.481, (1.535, 56.3)),
    (0.96467, 0.6, None),  # 15
    (INF, 0.2, (1.516, 64.1)),
    (INF, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.4462, -1.56694e-02, 8.62105e-04, -1.7187e-02, 6.2047e-03, 3.54602e-03, 0.0),
    2: (-10.3793, -5.41895e-02, 3.05195e-02, -5.97881e-02, 7.85564e-02, -1.47308e-10, 0.0),
    4: (-5.08519, -2.8541e-02, 2.29569e-01, -6.68341e-01, 6.32519e-01, 9.49563e-01, -1.4763e+00),
    5: (2.67765, -1.4525e-01, 5.73111e-02, 1.46406e-01, -4.74491e-01, 3.13487e-01, -1.39652e-01),
    6: (-31.4294, -2.64687e-01, 3.18828e-01, -6.74733e-01, 6.09816e-01, 6.72829e-03, -7.80642e-01),
    7: (-0.930969, -1.95465e-01, 1.88573e-01, -1.8306e-01, 9.65919e-02, -1.44797e-01, 4.53123e-02),
    8: (3.0, -1.20782e-01, -4.42803e-02, 8.86399e-02, -5.43961e-02, -4.33372e-02, 5.09685e-02),
    9: (0.75176, -7.31012e-02, -8.72535e-02, 3.57762e-02, 2.91774e-03, 9.81419e-03, 3.40623e-03),
    10: (-1.6989, 2.87498e-01, -6.30785e-01, 7.00692e-01, -4.93787e-01, 2.77554e-01, -8.3628e-02),
    11: (-1.5337, 9.98483e-02, -1.95914e-01, 1.99956e-01, -1.33804e-01, 6.01517e-02, -1.15447e-02),
    12: (-3.21641, -1.37547e-01, 1.12017e-01, -5.03326e-02, 8.37951e-03, -8.64107e-04, 1.17849e-04),
    13: (-8.49803, 9.45821e-03, -2.40883e-02, 6.33581e-02, -4.48417e-02, 1.24302e-02, -1.20879e-03),
    14: (5.0, -1.11584e-01, 3.01383e-02, -3.80918e-03, 3.55656e-04, 9.70251e-05, -2.34195e-05),
    15: (-5.75493, -5.40248e-02, 1.52886e-02, -3.71527e-03, 5.56196e-04, -4.88225e-05, 1.8394e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46710E/embodiment-3")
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
