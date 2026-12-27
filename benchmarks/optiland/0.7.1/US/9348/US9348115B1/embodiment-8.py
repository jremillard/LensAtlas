"""US9348115B1/embodiment-8: wide-angle lens, 5 elements, 1.37 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.37 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.183, 0.8, (1.544, 55.9)),  # 1
    (1.506, 2.516, None),
    (23.604, 4.414, (1.639, 23.5)),
    (17.234, 0.816, None),
    (INF, -0.211, None),  # 5: stop
    (1.25, 1.15, (1.544, 55.9)),
    (-2.403, 0.327, None),
    (-0.859, 0.3, (1.639, 23.5)),
    (-7.98, 0.05, None),
    (1.665, 0.571, (1.544, 55.9)),  # 10
    (-33.726, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.601, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.7721, 3.0376e-03, -1.7662e-04, -1.432e-05, 2.3192e-06, -1.3367e-07, 3.7265e-09, -4.2156e-11),
    2: (-0.93006, 3.7209e-03, -5.4847e-05, 4.3292e-03, -2.4181e-03, 6.5442e-04, -8.6434e-05, 4.2923e-06),
    3: (95.437, -2.0457e-02, 4.9152e-03, -1.4071e-03, 2.3149e-04, -1.4721e-05, 8.5132e-07, -1.361e-07),
    4: (-35.026, -4.3079e-02, 4.0632e-02, -1.6583e-02, 8.5001e-03, 0.0, 0.0, 0.0),
    6: (-7.2121, 3.7445e-01, -5.8594e-01, 7.6072e-01, -5.3227e-01, -6.0902e-04, 8.0315e-05, -4.2517e-06),
    7: (-3.527, -1.14e-01, -3.8494e-01, 2.1063e+00, -6.4607e+00, 1.0586e+01, -9.1851e+00, 3.3022e+00),
    8: (-3.896, -3.8147e-01, -1.149e-01, 1.7575e+00, -5.301e+00, 7.066e+00, -3.969e+00, 7.7188e-01),
    9: (28.71, 5.4494e-02, -5.5266e-01, 2.311e+00, -4.555e+00, 4.8377e+00, -2.6395e+00, 6.1021e-01),
    10: (-8.0788, -1.4628e-01, 5.8053e-02, 2.9482e-04, -7.9882e-02, 1.5458e-02, 6.6471e-03, -2.8916e-03),
    11: (-1.0, 4.2309e-02, -1.508e-01, 1.0761e-01, -4.1312e-02, -3.7715e-03, 5.3354e-03, -9.4193e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348115B1/embodiment-8")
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
