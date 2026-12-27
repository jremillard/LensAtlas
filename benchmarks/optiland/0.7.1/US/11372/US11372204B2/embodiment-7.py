"""US11372204B2/embodiment-7: miniature camera lens, 6 elements, 5.93 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.93 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.681, None),  # 1: stop
    (1.689, 1.226, (1.545, 56.1)),
    (-27.677, 0.038, None),
    (-34.761, 0.21, (1.634, 23.8)),
    (7.005, 0.361, None),  # 5
    (-8.578, 0.335, (1.607, 26.6)),
    (14.697, 0.065, None),
    (INF, 0.237, None),
    (42.907, 0.306, (1.686, 18.4)),
    (-11.81, 0.031, None),  # 10
    (-4.9, 0.337, (1.607, 26.6)),
    (-6.324, 0.544, None),
    (-3.517, 1.674, (1.582, 30.2)),
    (-31.927, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.214, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.49742, 7.8628e-03, 4.548e-04, 3.4106e-03, -1.0497e-02, 1.7469e-02, -1.7636e-02, 1.0139e-02, -3.1212e-03, 3.9278e-04),
    3: (0.0, -2.614e-01, 1.0101e+00, -2.2177e+00, 3.0896e+00, -2.8407e+00, 1.7226e+00, -6.643e-01, 1.4782e-01, -1.4452e-02),
    4: (90.0, -2.0087e-01, 1.2151e+00, -2.8046e+00, 3.949e+00, -3.6388e+00, 2.2016e+00, -8.4428e-01, 1.8751e-01, -1.8607e-02),
    5: (-43.338, 1.0069e-01, 4.1158e-01, -8.1342e-01, 9.0364e-01, -6.2371e-01, 7.3535e-01, -1.2226e+00, 1.0467e+00, -3.3728e-01),
    6: (56.76, 9.1143e-02, 5.5241e-01, -2.9278e+00, 1.1252e+01, -2.8421e+01, 4.5879e+01, -4.5366e+01, 2.501e+01, -5.8959e+00),
    7: (0.0, 2.0464e-02, -7.598e-02, 1.9569e+00, -1.0668e+01, 3.0968e+01, -5.4156e+01, 5.6618e+01, -3.2516e+01, 7.8157e+00),
    9: (0.0, -2.8729e-01, 3.821e-01, -1.3642e+00, 4.7437e+00, -1.3311e+01, 2.3622e+01, -2.5739e+01, 1.5619e+01, -3.9801e+00),
    10: (-65.63, -2.7338e-01, -9.7616e-01, 7.3711e+00, -2.1917e+01, 3.7266e+01, -3.9952e+01, 2.6975e+01, -1.0513e+01, 1.8186e+00),
    11: (0.6755, 3.3677e-02, -1.5065e+00, 8.6743e+00, -2.4339e+01, 4.0058e+01, -4.1466e+01, 2.6809e+01, -9.913e+00, 1.5923e+00),
    12: (0.0, 1.7105e-01, -2.0683e-01, 2.3132e-01, -2.2434e-01, 1.2149e-01, -2.0934e-02, -9.6684e-03, 4.8072e-03, -5.6779e-04),
    13: (-28.926, -2.6094e-02, 4.5868e-02, -5.359e-02, 6.1085e-02, -4.7114e-02, 2.214e-02, -6.1583e-03, 9.3684e-04, -6.0137e-05),
    14: (-90.0, 7.5789e-03, -1.3816e-02, 7.3625e-03, -3.0506e-03, 9.456e-04, -2.0309e-04, 2.8034e-05, -2.2194e-06, 7.7338e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372204B2/embodiment-7")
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
