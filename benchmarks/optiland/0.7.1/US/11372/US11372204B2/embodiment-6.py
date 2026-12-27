"""US11372204B2/embodiment-6: miniature camera lens, 6 elements, 5.92 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.92 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.611, None),  # 1: stop
    (1.6, 1.038, (1.544, 56)),
    (59.44, 0.024, None),
    (17.083, 0.21, (1.669, 19.5)),
    (4.726, 0.419, None),  # 5
    (-8.744, 0.34, (1.584, 28.2)),
    (-52.912, 0.127, None),
    (INF, 0.294, None),
    (-6.713, 0.288, (1.68, 18.4)),
    (-4.053, 0.03, None),  # 10
    (-3.841, 0.2, (1.544, 56)),
    (-93.785, 1.139, None),
    (-2.187, 0.64, (1.544, 56)),
    (-3.348, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.21, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.55346, 6.7647e-03, 1.581e-02, -4.5262e-02, 7.4664e-02, -6.7997e-02, 2.7871e-02, 1.9073e-04, -3.9512e-03, 9.1922e-04),
    3: (0.0, -4.4646e-01, 2.0598e+00, -5.0746e+00, 7.7239e+00, -7.6735e+00, 5.017e+00, -2.0922e+00, 5.0675e-01, -5.4436e-02),
    4: (77.988, -3.5206e-01, 2.1109e+00, -5.4298e+00, 8.8004e+00, -9.7604e+00, 7.5756e+00, -3.9959e+00, 1.2889e+00, -1.9038e-01),
    5: (-19.41, 7.642e-02, 7.2412e-01, -2.864e+00, 8.8411e+00, -1.9483e+01, 2.8772e+01, -2.6535e+01, 1.374e+01, -3.0567e+00),
    6: (58.624, 1.4434e-01, 2.6034e-01, -1.8533e+00, 8.5717e+00, -2.4094e+01, 4.1861e+01, -4.3613e+01, 2.4974e+01, -6.0493e+00),
    7: (0.0, 8.0503e-02, -1.5027e-01, 1.182e+00, -6.4546e+00, 1.9702e+01, -3.5793e+01, 3.8303e+01, -2.2182e+01, 5.3081e+00),
    9: (0.0, -2.2298e-01, 6.3136e-01, -5.9297e+00, 2.7427e+01, -7.9881e+01, 1.4528e+02, -1.6144e+02, 1.0032e+02, -2.6553e+01),
    10: (-28.632, -8.6777e-02, -1.6315e+00, 7.3673e+00, -1.6548e+01, 2.0655e+01, -1.5017e+01, 6.568e+00, -1.9159e+00, 3.9621e-01),
    11: (7.6548, 2.068e-01, -2.7766e+00, 1.2584e+01, -3.0095e+01, 4.3345e+01, -4.0302e+01, 2.4526e+01, -9.1551e+00, 1.5927e+00),
    12: (0.0, 1.09e-01, -4.8048e-01, 1.5132e+00, -2.8083e+00, 3.1009e+00, -2.1056e+00, 8.643e-01, -1.9664e-01, 1.8988e-02),
    13: (-6.8128, -3.2678e-03, -5.3872e-02, 6.6976e-02, -3.925e-02, 1.3744e-02, -2.8877e-03, 3.2901e-04, -1.4063e-05, -2.508e-07),
    14: (-0.059213, 5.9695e-02, -8.4432e-02, 6.0275e-02, -2.9425e-02, 1.0048e-02, -2.3756e-03, 3.6811e-04, -3.3117e-05, 1.3123e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372204B2/embodiment-6")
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
