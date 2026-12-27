"""US12775150B2/embodiment-5: wide-angle lens, 6 elements, 1.89 mm, f/2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.89 / 2.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (-53.6264, 0.55, (1.534, 56)),  # 1
    (2.5089, 1.263, None),
    (-2.3501, 0.954, (1.544, 56)),
    (-1.1559, 0.036, None),
    (1.6304, 0.407, (1.614, 25.6)),  # 5
    (1.0335, 0.204, None),
    (INF, -0.087, None),  # 7: stop
    (1.7477, 0.738, (1.544, 56)),
    (-2.4949, 0.047, None),
    (5.241, 0.281, (1.68, 18.2)),  # 10
    (2.6098, 0.267, None),
    (INF, 0.454, None),
    (-43.7281, 0.539, (1.642, 22.5)),
    (4.7845, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-90.0, -1.20475e-04, 2.1893e-03, -5.78657e-04, 7.85581e-05, -5.55652e-06, 1.6688e-07, 0.0, 0.0, 0.0),
    2: (0.191885, -2.66341e-03, 1.78356e-03, 5.32287e-03, -3.45715e-03, 1.29564e-03, -1.96344e-04, 0.0, 0.0, 0.0),
    3: (-1.42412, -7.70222e-02, 8.14372e-02, -4.49361e-02, 1.01577e-02, 1.3083e-03, -6.77592e-04, 0.0, 0.0, 0.0),
    4: (-6.28923, -4.84591e-02, 2.90243e-02, -4.9173e-03, -9.54721e-03, 9.02148e-03, -2.16861e-03, 0.0, 0.0, 0.0),
    5: (-5.03901, 1.29e-01, 9.92194e-02, -7.77496e-01, 1.21542e+00, -1.27002e+00, 5.60279e-01, 0.0, 0.0, 0.0),
    6: (-0.497552, -6.84393e-01, 1.51919e+00, 1.91039e+00, -3.81716e+01, 1.59846e+02, -3.484e+02, 3.99315e+02, -1.87775e+02, 0.0),
    8: (1.79464, -9.94287e-02, 4.97386e-01, -3.05776e-01, -2.9282e+00, 8.28173e+00, -7.06271e+00, 0.0, 0.0, 0.0),
    9: (0.025159, -9.2882e-01, 5.42058e+00, -1.92821e+01, 4.0711e+01, -4.64303e+01, 2.25051e+01, 0.0, 0.0, 0.0),
    10: (-64.9243, -1.1157e+00, 5.09366e+00, -1.80644e+01, 3.81819e+01, -4.65203e+01, 2.57376e+01, -2.40185e+00, 0.0, 0.0),
    11: (-23.5647, -1.81282e-01, 6.94614e-01, -1.36678e+00, 1.26126e+00, 2.39471e-01, -1.34755e+00, 7.17653e-01, 0.0, 0.0),
    13: (90.0, -2.75547e-01, 3.18297e-01, -7.30257e-01, 1.40626e+00, -1.7567e+00, 1.38807e+00, -6.59713e-01, 1.70871e-01, -1.85148e-02),
    14: (3.99932, -2.15581e-01, 1.35453e-01, -1.11045e-01, 7.14293e-02, -2.95783e-02, 6.50055e-03, -2.5271e-04, -1.5739e-04, 1.99034e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-5")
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
