"""US10698178B2/embodiment-10: miniature camera lens, 6 elements, 8.02 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.02 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.752, 0.514, (1.545, 56.1)),  # 1
    (9.849, 0.123, None),
    (-14.31, 0.25, (1.669, 19.4)),
    (13.137, 0.585, None),
    (INF, -0.535, None),  # 5: stop
    (1.949, 0.777, (1.544, 56)),
    (17.711, 0.638, None),
    (-4.054, 0.35, (1.582, 30.2)),
    (4.942, 0.051, None),
    (2.001, 0.439, (1.669, 19.4)),  # 10
    (4.561, 2.067, None),
    (-1.78, 0.25, (1.544, 56)),
    (-3.311, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.382, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.3707, -1.9871e-03, -5.8849e-03, 5.7676e-03, -1.7781e-03, 0.0, 0.0, 0.0),
    2: (-56.004, -1.5232e-02, 8.835e-03, -1.5429e-03, -4.4313e-04, 0.0, 0.0, 0.0),
    3: (-73.04, 2.2823e-02, -2.9243e-02, 1.2193e-02, -1.1327e-03, 0.0, 0.0, 0.0),
    4: (67.841, 1.4159e-02, -2.5729e-02, 1.1329e-02, -1.2038e-03, 0.0, 0.0, 0.0),
    6: (-0.45668, -4.4817e-02, 6.0834e-02, -3.2998e-02, 1.0583e-02, -1.8919e-03, 0.0, 0.0),
    7: (-88.908, -2.8436e-02, 1.0828e-01, -9.1638e-02, 3.0116e-02, -3.7817e-03, 0.0, 0.0),
    8: (1.2385, 1.2412e-01, 1.7237e-01, -3.8425e-01, 2.3238e-01, -4.5781e-02, 0.0, 0.0),
    9: (-50.079, -2.6667e-01, 1.1622e+00, -1.6015e+00, 9.5291e-01, -2.0176e-01, 0.0, 0.0),
    10: (-0.83632, -4.1489e-01, 8.1463e-01, -7.9189e-01, 3.5011e-01, -1.3604e-02, -2.3688e-02, 0.0),
    11: (12.212, -6.5299e-02, -2.6221e-02, 2.2201e-01, -2.4322e-01, 1.2532e-01, -3.0972e-02, 0.0),
    12: (0.2813, -3.9636e-02, -9.9926e-02, 3.9452e-01, -6.0131e-01, 5.1126e-01, -2.3185e-01, 4.328e-02),
    13: (2.4834, -4.5088e-02, -4.2732e-02, 1.7967e-01, -2.3387e-01, 1.6134e-01, -5.8165e-02, 8.5595e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698178B2/embodiment-10")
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
