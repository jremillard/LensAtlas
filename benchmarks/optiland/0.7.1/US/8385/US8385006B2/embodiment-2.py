"""US8385006B2/embodiment-2: miniature camera lens, 6 elements, 3.86 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.093, None),  # 1: stop
    (1.65159, 0.444, (1.544, 55.9)),
    (14.7235, 0.136, None),
    (-5.9316, 0.25, (1.634, 23.8)),
    (12.0121, 0.09, None),  # 5
    (1.92599, 0.283, (1.544, 55.9)),
    (2.28222, 0.633, None),
    (-1.77702, 0.511, (1.53, 55.8)),
    (-1.19214, 0.057, None),
    (3.4745, 0.344, (1.583, 30.2)),  # 10
    (1.66396, 0.329, None),
    (1.1886, 0.491, (1.53, 55.8)),
    (1.02568, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.151, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3327, -7.85373e-03, 7.31073e-03, -2.20177e-01, 2.79474e-01, -5.23152e-01, 4.0985e-01, -1.59291e-01),
    3: (-1.0, -1.28677e-01, -4.82706e-02, -2.60324e-01, 8.55972e-01, -1.07352e+00, -3.41665e-01, 1.15796e+00),
    4: (-10.0, 1.04817e-01, -9.02634e-02, 1.78923e-01, -2.5945e-01, 2.19885e-01, 2.09379e-01, -1.66574e-01),
    5: (-1.0, 1.6589e-01, -1.54308e-02, 5.57066e-02, 1.0499e-02, -1.04721e-01, 1.36113e-01, -1.46176e-02),
    6: (-1.29262, -8.17675e-02, -1.8169e-02, -1.07739e-02, 1.48959e-02, 5.53488e-03, -2.81837e-08, 0.0),
    7: (-1.09322, -3.27659e-02, -3.84875e-02, -6.41439e-03, 1.48897e-02, 1.34841e-03, -1.52594e-03, 0.0),
    8: (-1.75889, -9.75451e-02, 8.22654e-02, -1.12449e-01, 8.24219e-02, -7.49772e-03, -1.61432e-02, 2.49426e-03),
    9: (-1.36744, -3.8429e-02, 2.50924e-02, -3.24423e-02, 1.03709e-02, 7.64481e-03, 2.34446e-03, -2.77081e-03),
    10: (-4.3785, -2.95037e-02, 5.7521e-03, -4.01662e-03, 9.85076e-04, 1.69675e-05, -4.99459e-05, 4.8571e-06),
    11: (-9.94436, -3.44326e-03, -5.53589e-03, 2.16183e-04, 1.76276e-04, 2.49445e-06, -1.10618e-05, 1.29914e-06),
    12: (-7.49068, -6.32326e-02, 7.8431e-03, -2.20731e-04, 0.0, 0.0, 0.0, 0.0),
    13: (-5.8152, -4.14803e-02, 1.9614e-03, -9.00605e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8385006B2/embodiment-2")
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
