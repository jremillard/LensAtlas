"""US11054617B2/embodiment-1: miniature camera lens, 6 elements, 3.853 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.853 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.497, None),  # 1: stop
    (1.505, 0.785, (1.5286, 76.98)),
    (4.949, 0.09, None),
    (4.373, 0.229, (1.6614, 20.41)),
    (3.205, 0.304, None),  # 5
    (-52.054, 0.427, (1.5445, 55.99)),
    (-73.144, 0.112, None),
    (241.292, 0.293, (1.615, 25.92)),
    (9.737, 0.191, None),
    (4.957, 0.748, (1.5445, 55.99)),  # 10
    (-1.487, 0.168, None),
    (-5.498, 0.345, (1.5352, 56.09)),
    (1.25, 0.562, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.284, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.246, -2.72e-03, 9.44e-02, -2.65e-01, 4.62e-01, -4.49e-01, 2.31e-01, -4.84e-02),
    3: (15.0, -4.17e-02, -9.72e-02, 3.84e-01, -6.71e-01, 6.28e-01, -3.03e-01, 5.43e-02),
    4: (9.27, -1.32e-01, 5.96e-02, 9.77e-02, -2.41e-01, 2.73e-01, -1.63e-01, 3.86e-02),
    5: (9.1, -1.31e-01, 1.47e-01, -4.4e-01, 1.18e+00, -1.85e+00, 1.48e+00, -4.8e-01),
    6: (177.0, -1.35e-01, 1.56e-01, -7.67e-01, 1.65e+00, -2.05e+00, 1.3e+00, -3.1e-01),
    7: (-500.0, -1.63e-01, -1.28e-01, 9.53e-01, -2.79e+00, 3.82e+00, -2.55e+00, 6.73e-01),
    8: (-498.0, -2.39e-01, -4.92e-03, 7.03e-01, -1.79e+00, 2.02e+00, -1.1e+00, 2.26e-01),
    9: (2.22, -2.55e-01, 1.63e-01, -8.35e-02, 2.99e-02, 1.25e-02, -1.37e-02, 2.87e-03),
    10: (-32.6, 1.55e-02, -8.62e-02, 5.38e-02, -3.28e-02, 1.16e-02, -1.89e-03, 1.35e-04),
    11: (-9.28, 9.8e-02, -4.16e-02, -6.15e-03, 6.34e-03, -1.41e-03, 1.15e-04, -1.97e-06),
    12: (-0.848, -1.51e-01, 8.76e-02, -2.6e-02, 6.5e-03, -1.39e-03, 1.87e-04, -1.1e-05),
    13: (-9.8, -1.23e-01, 6.77e-02, -2.8e-02, 7.29e-03, -1.14e-03, 1.02e-04, -4.04e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11054617B2/embodiment-1")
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
