"""US11668907B2/embodiment-9: miniature camera lens, 6 elements, 7.25 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.25 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.755, None),  # 1: stop
    (1.63, 1.163, (1.545, 56.1)),
    (16.374, 0.03, None),
    (5.331, 0.23, (1.669, 19.4)),
    (2.756, 0.863, None),  # 5
    (-13.274, 0.246, (1.534, 55.9)),
    (46.302, 0.045, None),
    (INF, 0.258, None),
    (-5.992, 0.245, (1.544, 56)),
    (6.889, 1.119, None),  # 10
    (-3.53, 0.501, (1.669, 19.4)),
    (-2.104, 0.03, None),
    (-2.003, 0.44, (1.544, 56)),
    (-3.916, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3475, 3.126e-03, 3.7833e-03, -1.1662e-02, 1.662e-02, -1.113e-02, 3.7616e-03, -6.0436e-04, 0.0, 0.0),
    3: (0.0, -3.8267e-01, 1.01e+00, -1.329e+00, 9.8962e-01, -4.2783e-01, 1.004e-01, -9.9487e-03, 0.0, 0.0),
    4: (0.0, -3.106e-01, 8.4018e-01, -8.2095e-01, 1.4867e-01, 2.8832e-01, -1.9903e-01, 3.943e-02, 0.0, 0.0),
    5: (0.0, 3.6846e-02, 9.1386e-02, 3.5128e-02, -6.9158e-02, -3.477e-01, 5.8108e-01, -2.3777e-01, 0.0, 0.0),
    6: (19.65, 1.5364e-01, -3.177e-01, 2.0777e-01, -3.048e-01, 2.2207e-01, 3.6919e-01, -7.7589e-01, 0.0, 0.0),
    7: (0.0, 1.0537e-01, -6.074e-01, 8.508e-01, -2.4632e+00, 4.447e+00, -3.8894e+00, 1.1651e+00, 0.0, 0.0),
    9: (0.0, -1.7514e-01, -1.0816e-01, -2.2784e+00, 1.0821e+01, -2.637e+01, 3.3617e+01, -1.7257e+01, 0.0, 0.0),
    10: (0.0, -3.4163e-02, -4.478e-02, -4.6149e-01, 2.5037e+00, -4.7987e+00, 4.6545e+00, -1.907e+00, -1.3824e-01, 2.0355e-01),
    11: (0.0, -1.261e-02, 1.249e-01, -1.9729e-01, 1.7295e-01, -9.509e-02, 3.4377e-02, -8.3529e-03, 1.3384e-03, -1.1004e-04),
    12: (0.0, 3.5284e-02, 1.7237e-02, -8.0854e-02, 1.1736e-01, -8.5362e-02, 3.5546e-02, -8.6693e-03, 1.1862e-03, -7.3237e-05),
    13: (0.0, 1.3594e-01, -2.469e-01, 2.2373e-01, -4.3399e-02, -5.7799e-02, 4.8393e-02, -1.6738e-02, 2.865e-03, -1.992e-04),
    14: (0.0, 3.5264e-02, -1.4056e-01, 1.5149e-01, -8.342e-02, 2.4974e-02, -3.1182e-03, -2.8027e-04, 1.2762e-04, -1.0722e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-9")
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
