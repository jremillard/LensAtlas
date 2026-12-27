"""US9097877B2/embodiment-3: miniature camera lens, 5 elements, 2.8 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.8 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.667, 0.322, (1.544, 55.9)),  # 1
    (4.779, 0.012, None),
    (INF, 0.193, None),  # 3: stop
    (3.009, 0.547, (1.544, 55.9)),
    (-21.379, 0.299, None),  # 5
    (-1.466, 0.62, (1.544, 55.9)),
    (-0.971, 0.04, None),
    (-9.007, 0.25, (1.64, 23.3)),
    (7.851, 0.05, None),
    (1.118, 0.45, (1.544, 55.9)),  # 10
    (0.905, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.526, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.007, -6.6728e-02, -1.0819e-01, 2.2883e-01, -4.8883e-02, -3.2977e+00, 7.318e+00, -5.3229e+00),
    2: (1.0, -2.4405e-01, -1.2064e-01, -6.0253e-02, -4.7125e-01, 8.2626e-01, -9.4922e-01, 1.1871e+00),
    4: (-0.34725, -2.4018e-01, -4.6514e-01, 5.7935e-01, -1.6294e+00, -1.455e+00, 2.2518e+00, 2.0205e+00),
    5: (-30.0, -7.0324e-02, -3.6632e-01, 1.5624e-03, 4.3265e-02, 5.0513e-02, -1.0839e-01, 1.9135e-01),
    6: (-8.9848, -6.6362e-02, -7.4835e-02, -2.0564e-01, 1.2901e-01, 1.7518e-01, 1.6291e-01, -1.8267e-01),
    7: (-0.61951, -1.7693e-01, 1.8397e-01, -3.0443e-02, -2.7022e-02, -9.9556e-03, -4.0313e-04, 4.0931e-02),
    8: (-1.0, -5.5206e-01, -5.4258e-02, 1.9433e-01, 9.6628e-02, -2.7304e-03, -2.6847e-02, -1.1666e-02),
    9: (-7.3002, -3.9746e-01, 1.0931e-01, 7.0337e-03, 3.0605e-02, 9.7079e-03, -5.4642e-03, -2.9376e-03),
    10: (-7.5388, -5.7864e-03, -1.3181e-01, 9.0925e-02, -2.7113e-02, 3.0628e-03, 0.0, 0.0),
    11: (-4.1235, -5.6962e-02, -7.1836e-03, 6.6571e-03, -1.6761e-03, 1.1117e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9097877B2/embodiment-3")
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
