"""US9746645B1/embodiment-4: miniature camera lens, 6 elements, 6.243 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.243 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (8.057802026, 1.109, (1.545, 55.96)),
    (89.95557525, 0.0, None),
    (INF, 0.596, None),
    (14.03878719, 0.375, (1.642, 22.46)),  # 5
    (7.742481371, 0.172, None),
    (24.46403815, 0.78, (1.545, 55.96)),
    (9.660902729, 0.178, None),
    (4.862669783, 0.939, (1.545, 55.96)),
    (24.66159883, 0.778, None),  # 10
    (-5.406092341, 1.6, (1.545, 55.96)),
    (-1.671423627, 0.1, None),
    (3.393740844, 0.995, (1.642, 22.46)),
    (1.411726001, 1.547, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-12.12279, 8.88987e-03, -1.429395e-02, 1.237155e-02, -6.330313e-03, 1.830506e-03, -2.786497e-04, 1.707379e-05, 1.181645e-09),
    3: (0.0, -6.388825e-03, -2.128624e-03, 1.437273e-03, -8.215944e-04, 2.508048e-04, -4.108904e-05, 2.625075e-06, 0.0),
    5: (0.0, -1.117168e-02, -5.143083e-03, 5.532378e-04, 8.513703e-04, -4.751372e-04, 9.904292e-05, -8.03724e-06, 0.0),
    6: (-14.46121, 5.55805e-03, -9.574147e-03, 3.818339e-03, -9.071892e-04, 1.290354e-04, -1.068103e-05, 3.878597e-07, 0.0),
    7: (0.0, 4.307259e-03, -1.580444e-03, -1.297741e-04, 1.482849e-04, -4.706618e-05, 5.962959e-06, -2.532473e-07, 0.0),
    8: (0.0, -2.009111e-02, 2.229712e-03, -1.71479e-04, -1.322103e-05, -3.386546e-06, 7.879694e-07, -2.736893e-08, 0.0),
    9: (-0.3304797, -1.672097e-02, 3.388259e-04, 2.289282e-05, -3.420685e-06, -3.073654e-06, 5.661977e-07, -2.457669e-08, 0.0),
    10: (0.0, -4.679401e-03, -3.425368e-04, -1.679399e-04, 3.457439e-05, -4.219821e-06, 3.346933e-07, -9.918082e-09, 0.0),
    11: (0.7412582, -8.5167e-03, -3.11218e-04, 6.840615e-04, -2.492236e-04, 4.073403e-05, -2.926407e-06, 7.668857e-08, 0.0),
    12: (-1.356689, 2.101072e-02, -9.028322e-03, 2.206748e-03, -3.777988e-04, 4.023812e-05, -2.214484e-06, 4.774192e-08, 0.0),
    13: (-19.91639, 8.590919e-03, -2.104724e-03, 2.548177e-04, -2.168604e-05, 1.136011e-06, -3.201766e-08, 3.683801e-10, 0.0),
    14: (-4.381017, -1.061157e-04, -1.899345e-04, 9.13886e-06, -1.641025e-07, -2.162088e-10, 3.18846e-11, -1.851126e-13, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746645B1/embodiment-4")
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
