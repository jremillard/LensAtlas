"""US12775150B2/embodiment-7: wide-angle lens, 6 elements, 1.95 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.95 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.1571, 0.6, (1.729, 54.7)),  # 1
    (2.0008, 1.111, None),
    (-2.6162, 0.854, (1.544, 56)),
    (-1.5576, 0.03, None),
    (2.1668, 0.54, (1.669, 19.5)),  # 5
    (1.5437, 0.183, None),
    (INF, -0.051, None),  # 7: stop
    (2.5546, 0.881, (1.544, 56)),
    (-1.2131, 0.03, None),
    (6.1211, 0.35, (1.669, 19.5)),  # 10
    (1.8157, 0.243, None),
    (INF, 0.428, None),
    (4.166, 0.693, (1.544, 56)),
    (2.5239, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.399, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-6.45268, -3.53447e-02, 6.3296e-02, -4.08319e-02, 1.38406e-02, -1.97424e-03, 8.354e-06, 0.0, 0.0, 0.0),
    4: (-8.12339, 2.7995e-02, -1.6581e-02, 5.51718e-02, -6.52144e-02, 3.58518e-02, -6.51584e-03, 0.0, 0.0, 0.0),
    5: (-8.31626, 1.12813e-01, -1.90344e-01, 2.66946e-01, -5.69039e-01, 6.30614e-01, -2.254e-01, 0.0, 0.0, 0.0),
    6: (-6.65981, -1.97094e-01, 1.13874e+00, -5.60338e+00, 1.82603e+01, -3.18019e+01, 2.41624e+01, 0.0, 0.0, 0.0),
    8: (0.104347, -6.93463e-02, 1.66301e-01, 2.24555e-01, -3.16419e+00, 7.44997e+00, -4.97928e+00, 0.0, 0.0, 0.0),
    9: (-0.574728, -1.90933e-01, 1.51841e+00, -6.26931e+00, 1.29519e+01, -1.40957e+01, 6.39709e+00, 0.0, 0.0, 0.0),
    10: (23.3939, -5.91763e-01, 2.44226e+00, -1.03237e+01, 2.57384e+01, -3.92556e+01, 3.26502e+01, -1.11747e+01, 0.0, 0.0),
    11: (-17.976, -4.59761e-02, 1.30835e-01, -3.18475e-01, 3.83345e-01, -2.49813e-01, 1.16658e-01, -3.26256e-02, 0.0, 0.0),
    13: (2.26634, -2.69798e-01, 3.08532e-01, -3.74741e-01, 3.69682e-01, -2.42594e-01, 1.00769e-01, -2.55314e-02, 3.60922e-03, -2.18835e-04),
    14: (0.225504, -2.29118e-01, 1.62502e-01, -1.26117e-01, 7.62139e-02, -3.32265e-02, 1.0144e-02, -2.0569e-03, 2.45059e-04, -1.27733e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-7")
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
