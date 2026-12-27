"""US10627600B2/embodiment-10: miniature camera lens, 7 elements, 4.67 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.67 / 1.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.251, 0.356, (1.545, 56.1)),  # 1
    (7.106, -0.069, None),
    (INF, 0.367, None),  # 3: stop
    (5.129, 0.746, (1.544, 56)),
    (-4.453, 0.02, None),  # 5
    (6.15, 0.259, (1.639, 23.2)),
    (2.601, 0.855, None),
    (16.356, 0.332, (1.688, 18.7)),
    (6.783, 0.101, None),
    (-6.477, 0.736, (1.544, 56)),  # 10
    (-2.097, 0.02, None),
    (3.034, 0.696, (1.544, 56)),
    (2.987, 1.075, None),
    (-29.828, 0.319, (1.544, 56)),
    (2.867, 0.5, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.11, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-4.1439, -3.0608e-02, -5.3955e-03, -4.6425e-03, 3.0873e-03, -4.1775e-04, 0.0, 0.0, 0.0, 0.0),
    2: (-25.905, -4.0059e-02, -1.4047e-02, 8.8689e-03, -1.492e-03, 1.193e-04, 0.0, 0.0, 0.0, 0.0),
    4: (4.8721, -1.2351e-02, -1.3077e-02, 1.1978e-02, -3.1136e-03, 1.4974e-04, 0.0, 0.0, 0.0, 0.0),
    5: (-44.123, -3.0973e-02, 2.293e-03, 1.0483e-03, -5.3118e-04, 3.0707e-05, 0.0, 0.0, 0.0, 0.0),
    6: (-0.59824, -7.7867e-02, 2.5736e-02, -1.1944e-02, 2.9195e-03, -2.091e-04, 0.0, 0.0, 0.0, 0.0),
    7: (-0.4829, -1.0953e-01, 6.4711e-02, -4.0644e-02, 1.5187e-02, -3.1642e-03, 2.6829e-04, 0.0, 0.0, 0.0),
    8: (70.052, -8.951e-02, 2.5695e-02, -1.1661e-02, 5.5146e-03, -2.4634e-03, 4.065e-04, 0.0, 0.0, 0.0),
    9: (2.7943, -1.2326e-01, 6.2604e-02, -2.9171e-02, 9.2676e-03, -1.9159e-03, 1.8896e-04, 0.0, 0.0, 0.0),
    10: (-24.857, -3.0222e-02, 6.4161e-02, -4.7932e-02, 1.9854e-02, -4.6294e-03, 5.8145e-04, -3.132e-05, 0.0, 0.0),
    11: (-0.9701, 5.3401e-02, -3.2959e-02, 1.9556e-02, -9.1264e-03, 2.8048e-03, -4.3548e-04, 2.5594e-05, 0.0, 0.0),
    12: (-24.499, 1.1469e-01, -1.2585e-01, 8.56e-02, -4.3985e-02, 1.5795e-02, -3.8095e-03, 5.8685e-04, -5.2219e-05, 2.0411e-06),
    13: (-16.397, 5.0717e-02, -3.0087e-02, 8.1997e-03, -1.5818e-03, 2.3103e-04, -2.5618e-05, 2.0154e-06, -9.6313e-08, 2.0253e-09),
    14: (-77.902, -8.8182e-02, 2.2284e-02, -2.9985e-03, 3.2743e-04, -3.3299e-05, 2.6832e-06, -1.4135e-07, 4.1791e-09, -5.2395e-11),
    15: (-3.7066, -7.291e-02, 2.3066e-02, -5.9068e-03, 1.0596e-03, -1.2122e-04, 8.6304e-06, -3.7042e-07, 8.784e-09, -8.8586e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627600B2/embodiment-10")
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
