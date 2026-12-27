"""US9804359B2/example-1: miniature camera lens, 6 elements, 5.39 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.39 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.803, 0.599, (1.5346, 56.1)),  # 1: stop
    (75.088, 0.044, None),
    (17.983, 0.24, (1.6355, 23.9)),
    (2.763, 0.392, None),
    (2.835, 0.294, (1.5346, 56.1)),  # 5
    (2.499, 0.079, None),
    (10.641, 1.266, (1.5346, 56.1)),
    (-7.103, 0.586, None),
    (9.085, 0.915, (1.6355, 23.9)),
    (-20.46, 0.326, None),  # 10
    (-3.909, 0.327, (1.5346, 56.1)),
    (4.363, 0.14, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.824, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.577e-03, 1.491e-02, -2.507e-02, 1.004e-02, 7.42e-03, -5.583e-03, -5.237e-04),
    2: (0.0, 1.968e-01, -4.838e-01, 5.798e-01, -3.688e-01, 1.006e-01, 3.327e-03, -5.583e-03),
    3: (0.0, 2.062e-01, -5.05e-01, 6.018e-01, -3.339e-01, 4.381e-02, 3.039e-02, -8.025e-03),
    4: (0.0, 4.758e-02, -1.038e-01, 1.479e-01, -6.283e-02, -5.044e-03, 4.647e-03, 3.424e-03),
    5: (0.0, -1.081e-01, -5.34e-02, 6.032e-02, -5.856e-02, 5.469e-02, -4.127e-02, 1.202e-02),
    6: (0.0, -9.592e-02, -2.052e-02, -1.48e-03, 1.644e-02, -1.316e-02, 1.724e-03, 1.396e-03),
    7: (0.0, -5.592e-04, 2.119e-02, -2.618e-02, 9.699e-03, -2.323e-04, 3.632e-04, -2.301e-04),
    8: (0.0, -4.649e-02, 3.08e-02, -1.554e-02, 6.892e-03, -4.493e-04, -6.392e-04, 1.364e-04),
    9: (0.0, -7.032e-02, 8.799e-03, -8.14e-03, 9.721e-04, 1.048e-03, -4.594e-04, 6.309e-05),
    10: (0.0, 2.83e-03, -1.212e-02, 1.612e-03, 2.672e-05, 9.905e-07, 1.981e-08, -1.506e-07),
    11: (0.0, -6.701e-03, 1.791e-03, 4.443e-05, 5.991e-06, -3.271e-06, 1.764e-07, 3.35e-09),
    12: (0.0, -5.308e-02, 1.114e-02, -1.312e-03, 6.144e-05, -2.698e-07, 2.622e-08, -7.225e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9804359B2/example-1")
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
