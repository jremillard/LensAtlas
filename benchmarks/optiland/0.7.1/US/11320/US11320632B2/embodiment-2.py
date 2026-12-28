"""US11320632B2/embodiment-2: miniature camera lens, 7 elements, 4.31 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.31 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.8308, 0.7752, (1.544, 56.1)),  # 1: stop
    (6.2824, 0.0847, None),
    (6.861, 0.2, (1.661, 20.4)),
    (3.258, 0.1828, None),
    (3.2915, 0.3477, (1.544, 56.1)),  # 5
    (3.5544, 0.0538, None),
    (2.8234, 0.23, (1.544, 56.1)),
    (5.1757, 0.4972, None),
    (-1000.0, 0.3274, (1.65, 21.5)),
    (-1000.0, 0.166, None),  # 10
    (1000.0, 0.58, (1.614, 26)),
    (-1000.0, 0.1257, None),
    (1.821, 0.575, (1.537, 55.7)),
    (1.2228, 0.2594, None),
    (INF, 0.11, (1.518, 64.2)),  # 15
    (INF, 0.6413, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.656, 1.7e-02, 6.1e-02, -1.91e-01, 3.45e-01, -3.91e-01, 2.76e-01, -1.18e-01, 2.8e-02, -3e-03),
    2: (-29.549, 2.4e-02, -1.75e-01, 2.27e-01, -1.4e-01, 1.3e-02, 3.9e-02, -2.8e-02, 8e-03, -1e-03),
    3: (-31.058, 2.9e-02, -2.35e-01, 2.36e-01, 1.78e-01, -6.2e-01, 6.43e-01, -3.46e-01, 9.7e-02, -1.1e-02),
    4: (4.285, 5e-03, -1.64e-01, 3.6e-02, 6.43e-01, -1.605e+00, 2.015e+00, -1.469e+00, 5.92e-01, -1.02e-01),
    5: (-11.842, 1.3e-02, 9.4e-02, -7.91e-01, 2.3e+00, -4.209e+00, 4.814e+00, -3.282e+00, 1.228e+00, -1.95e-01),
    6: (-43.654, -8.2e-02, 3.24e-01, -1.289e+00, 3.146e+00, -5.876e+00, 7.418e+00, -5.593e+00, 2.264e+00, -3.8e-01),
    7: (-0.42, -2.23e-01, 5.89e-01, -1.974e+00, 5.123e+00, -9.881e+00, 1.2421e+01, -9.265e+00, 3.709e+00, -6.15e-01),
    8: (-2.376, -2.9e-02, -6.4e-02, 4.29e-01, -1.093e+00, 1.409e+00, -1.004e+00, 4.04e-01, -9.1e-02, 1.1e-02),
    9: (0.0, 1.07e-01, -1.122e+00, 3.496e+00, -6.753e+00, 8.525e+00, -7.072e+00, 3.709e+00, -1.114e+00, 1.46e-01),
    10: (0.0, 3.97e-01, -1.761e+00, 3.408e+00, -4.196e+00, 3.399e+00, -1.796e+00, 5.94e-01, -1.11e-01, 9e-03),
    11: (0.0, 6.23e-01, -1.6e+00, 2.343e+00, -2.377e+00, 1.623e+00, -7.24e-01, 2.01e-01, -3.1e-02, 2e-03),
    12: (0.0, 2.2e-01, -2.72e-01, 1.68e-01, -7.2e-02, 2.3e-02, -5e-03, 1e-03, 0.0, 0.0),
    13: (-10.608, -1.98e-01, 7.7e-02, -1.2e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-6.924, -1.02e-01, 2.9e-02, -5e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11320632B2/embodiment-2")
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
