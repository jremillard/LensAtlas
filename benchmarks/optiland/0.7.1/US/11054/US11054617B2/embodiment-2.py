"""US11054617B2/embodiment-2: miniature camera lens, 6 elements, 3.876 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.876 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.503, None),  # 1: stop
    (1.503, 0.792, (1.5285, 95.27)),
    (4.942, 0.093, None),
    (4.367, 0.23, (1.6614, 20.41)),
    (3.204, 0.308, None),  # 5
    (-53.442, 0.433, (1.5445, 55.99)),
    (-56.772, 0.118, None),
    (133.154, 0.266, (1.615, 25.92)),
    (8.996, 0.191, None),
    (4.988, 0.748, (1.5445, 55.99)),  # 10
    (-1.494, 0.165, None),
    (-5.488, 0.336, (1.5352, 56.09)),
    (1.255, 0.567, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.284, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.25, -3e-03, 9.42e-02, -2.65e-01, 4.62e-01, -4.49e-01, 2.31e-01, -4.84e-02),
    3: (15.1, -4.15e-02, -9.71e-02, 3.84e-01, -6.72e-01, 6.28e-01, -3.03e-01, 5.45e-02),
    4: (9.29, -1.32e-01, 5.96e-02, 9.78e-02, -2.41e-01, 2.74e-01, -1.63e-01, 3.86e-02),
    5: (9.11, -1.32e-01, 1.47e-01, -4.4e-01, 1.18e+00, -1.85e+00, 1.48e+00, -4.81e-01),
    6: (373.0, -1.36e-01, 1.56e-01, -7.67e-01, 1.65e+00, -2.05e+00, 1.3e+00, -3.11e-01),
    7: (-500.0, -1.63e-01, -1.28e-01, 9.53e-01, -2.79e+00, 3.82e+00, -2.55e+00, 6.73e-01),
    8: (-500.0, -2.41e-01, -5.93e-03, 7.02e-01, -1.79e+00, 2.02e+00, -1.1e+00, 2.26e-01),
    9: (7.52, -2.54e-01, 1.63e-01, -8.36e-02, 2.98e-02, 1.24e-02, -1.37e-02, 2.88e-03),
    10: (-27.6, 1.76e-02, -8.58e-02, 5.39e-02, -3.28e-02, 1.17e-02, -1.88e-03, 1.36e-04),
    11: (-9.44, 9.82e-02, -4.16e-02, -6.17e-03, 6.33e-03, -1.41e-03, 1.15e-04, -1.77e-06),
    12: (-0.849, -1.51e-01, 8.76e-02, -2.6e-02, 6.5e-03, -1.39e-03, 1.87e-04, -1.1e-05),
    13: (-10.2, -1.23e-01, 6.77e-02, -2.8e-02, 7.29e-03, -1.14e-03, 1.02e-04, -4.04e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11054617B2/embodiment-2")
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
