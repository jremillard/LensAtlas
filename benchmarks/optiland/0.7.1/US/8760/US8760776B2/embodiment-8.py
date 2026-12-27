"""US8760776B2/embodiment-8: miniature camera lens, 4 elements, 2.03 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.03 / 2.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (1.63644, 0.41, (1.544, 55.9)),
    (-1.18364, 0.05, None),
    (-6.9377, 0.29, (1.634, 23.8)),
    (1.57578, 0.287, None),  # 5
    (-1.32658, 0.5, (1.544, 55.9)),
    (-0.44361, 0.05, None),
    (-81.9672, 0.321, (1.53, 55.8)),
    (0.5786, 0.3, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.63294, -1.50737e-01, -8.49213e-01, -4.9003e-01, -8.61185e+00, 0.0, 0.0, 0.0),
    3: (-24.7945, -1.06388e+00, 1.60885e+00, -6.02775e+00, 6.11792e+00, 0.0, 0.0, 0.0),
    4: (85.7803, 7.76085e-01, -7.32485e+00, 3.60153e+01, -9.46959e+01, 1.10315e+02, 0.0, 0.0),
    5: (-10.6905, 4.71841e-01, -2.2196e+00, 8.13537e+00, -8.72953e+00, 0.0, 0.0, 0.0),
    6: (-0.0283924, -8.88681e-02, -1.83895e+00, 1.38118e+01, -7.79581e+01, 4.62536e+02, -1.14086e+03, 9.43168e+02),
    7: (-3.48968, -1.19041e+00, 2.66234e+00, -3.61996e+00, -3.91074e+00, 2.28557e+01, 1.97434e+01, -5.7798e+01),
    8: (-90.0, -4.72397e-01, 6.62598e-01, -2.69361e-01, -1.2114e-01, -4.0372e-02, 3.27788e-01, -1.70769e-01),
    9: (-8.01939, -4.97947e-01, 7.5778e-01, -9.37072e-01, 6.06489e-01, -8.00114e-02, -1.25309e-01, 5.13624e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-8")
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
