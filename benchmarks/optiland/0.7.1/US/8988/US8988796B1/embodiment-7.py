"""US8988796B1/embodiment-7: wide-angle lens, 4 elements, 1.57 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.57 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.052, None),  # 1: stop
    (1.142, 0.279, (1.544, 55.9)),
    (4.008, 0.159, None),
    (-4.075, 0.614, (1.544, 55.9)),
    (-0.608, 0.142, None),  # 5
    (-0.255, 0.23, (1.634, 23.8)),
    (-0.487, 0.03, None),
    (0.636, 0.414, (1.535, 55.7)),
    (0.998, 0.5, None),
    (INF, 0.175, (1.517, 64.2)),  # 10
    (INF, 0.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.54318, 1.1275e-01, -1.435e+00, 6.0529e+00, 4.7148e+01, -1.4571e+02, -3.8164e+03, 1.5882e+04),
    3: (69.324, -3.4138e-01, -2.7321e+00, 2.074e+01, -7.0776e+01, -1.4998e+03, 1.2389e+04, -2.9058e+04),
    4: (60.179, -6.6571e-01, 4.9846e-01, -4.5807e+00, -1.7027e+02, 1.213e+03, -4.4615e+03, 6.2425e+03),
    5: (-0.48138, -8.5384e-02, -6.6518e-01, -2.1554e-01, -7.9977e+00, 2.5638e+01, -4.3167e+01, 7.2938e+01),
    6: (-1.1103, 5.4423e+00, -3.5666e+01, 1.3446e+02, -2.5131e+02, -7.3665e+01, 1.1117e+03, -1.26e+03),
    7: (-3.0258, 4.5345e-01, -4.9768e+00, 1.9752e+01, -4.2912e+01, 5.3544e+01, -3.5702e+01, 1.0063e+01),
    8: (-0.93042, -7.7223e-01, 9.4468e-01, -1.3669e+00, 1.1409e+00, -5.2307e-01, 1.2365e-01, -1.1645e-02),
    9: (-5.1455, 7.02e-01, -1.585e+00, 1.7028e+00, -1.1082e+00, 4.3302e-01, -9.2838e-02, 8.3092e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8988796B1/embodiment-7")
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
