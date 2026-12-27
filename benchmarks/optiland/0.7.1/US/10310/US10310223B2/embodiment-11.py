"""US10310223B2/embodiment-11: miniature camera lens, 6 elements, 9.2 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.2 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.82, None),  # 1: stop
    (3.504, 1.6, (1.544, 55.9)),
    (-16.441, 0.379, None),
    (-11.717, 0.5, (1.639, 23.3)),
    (-3.98, 0.258, None),  # 5
    (5.57, 0.419, (1.66, 20.4)),
    (1.444, 2.304, None),
    (-9.874, 0.822, (1.639, 23.3)),
    (-6.091, 0.35, None),
    (18.701, 0.785, (1.544, 55.9)),  # 10
    (-4.141, 0.692, None),
    (-4.312, 0.48, (1.515, 56.5)),
    (28.171, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.958, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.042068, 4.0771e-04, -5.1438e-05, 9.3272e-05, -2.3444e-05, 1.9715e-06, 0.0, 0.0),
    3: (45.253, 5.2264e-03, 2.7063e-03, -1.3517e-03, 2.6225e-04, -1.6787e-05, 0.0, 0.0),
    4: (-89.271, -1.4365e-02, 1.8692e-02, -9.1805e-03, 2.5022e-03, -3.1397e-04, 1.3406e-05, 0.0),
    5: (-16.265, 2.1959e-02, -5.4763e-03, 2.7664e-03, -1.1933e-03, 3.9624e-04, -4.5889e-05, 0.0),
    6: (-7.906, 2.4214e-02, -2.205e-02, 1.1203e-02, -3.2983e-03, 5.8383e-04, -4.912e-05, 0.0),
    7: (-1.3194, -3.0565e-02, 1.4004e-02, -3.4527e-03, 7.9158e-04, -1.1405e-04, 0.0, 0.0),
    8: (-4.7133, -1.3025e-02, 2.1021e-03, -6.7806e-05, 1.4425e-05, -3.2189e-06, 0.0, 0.0),
    9: (-64.132, -6.323e-02, 3.5236e-02, -1.6113e-02, 4.6547e-03, -7.8802e-04, 7.2083e-05, -2.7634e-06),
    10: (32.665, -3.9687e-02, 2.9089e-02, -1.1151e-02, 2.2019e-03, -2.3763e-04, 1.3747e-05, -3.3658e-07),
    11: (0.94266, -1.2164e-02, 1.5289e-02, -2.545e-03, -2.8635e-04, 1.4163e-04, -1.6511e-05, 6.7268e-07),
    12: (0.77892, -4.3127e-02, 3.1116e-02, -7.1692e-03, 9.3807e-04, -7.1278e-05, 2.9419e-06, -4.9891e-08),
    13: (8.3695, -4.8918e-02, 1.8079e-02, -3.4172e-03, 4.1418e-04, -3.437e-05, 2.0134e-06, -6.3087e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-11")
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
