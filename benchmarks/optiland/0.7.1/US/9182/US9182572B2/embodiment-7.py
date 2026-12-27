"""US9182572B2/embodiment-7: miniature camera lens, 5 elements, 2.83 mm, f/2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.83 / 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.077, None),  # 1: stop
    (1.601, 0.405, (1.544, 55.9)),
    (-69.318, 0.225, None),
    (-1.278, 0.23, (1.64, 23.3)),
    (-2.958, 0.051, None),  # 5
    (2.087, 0.313, (1.544, 55.9)),
    (-6.442, 0.415, None),
    (-0.651, 0.26, (1.64, 23.3)),
    (-0.998, 0.03, None),
    (0.998, 0.741, (1.535, 55.7)),  # 10
    (1.012, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6905, -6.4564e-02, 7.2762e-01, -7.2977e+00, 2.9486e+01, -6.3586e+01, 5.1458e+01, 0.0),
    3: (-99.0, -1.933e-01, -1.5072e+00, 8.6272e+00, -3.6651e+01, 7.3079e+01, -5.358e+01, 0.0),
    4: (-0.89218, -5.9484e-02, -1.8177e+00, 1.067e+01, -3.3778e+01, 5.4542e+01, -1.9627e+01, -2.0375e+01),
    5: (-4.8464, -1.3097e-02, -2.6793e+00, 1.3673e+01, -3.2307e+01, 4.1299e+01, -2.6284e+01, 6.0812e+00),
    6: (-3.6524, 1.6124e-01, -1.5958e+00, 4.591e+00, -6.8176e+00, 4.6454e+00, -4.9996e-01, -9.4569e-01),
    7: (-98.889, 3.6286e-01, -1.6917e-01, -2.7215e+00, 8.1136e+00, -1.0459e+01, 6.5332e+00, -1.6185e+00),
    8: (-5.3082, 1.1467e-01, 3.2026e-01, -1.599e+00, 1.7486e+00, -2.6871e-01, -4.0205e-01, 1.2012e-01),
    9: (-5.4845, -1.0761e-01, 8.1471e-01, -1.8406e+00, 2.013e+00, -1.0723e+00, 2.5163e-01, -1.6988e-02),
    10: (-8.6389, -1.7309e-01, 1.1913e-01, -1.3134e-01, 9.3423e-02, -3.3191e-02, 5.7334e-03, -3.8846e-04),
    11: (-4.9341, -9.1099e-02, 4.327e-02, -2.0652e-02, 6.6096e-03, -1.3003e-03, 1.3913e-04, -5.9983e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182572B2/embodiment-7")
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
