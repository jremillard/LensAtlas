"""US10895716B2/embodiment-3: miniature camera lens, 6 elements, 2.69 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.69 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.081, None),  # 1: stop
    (2.172, 0.384, (1.649, 18.4)),
    (2.472, 0.113, None),
    (1.194, 0.18, (1.649, 18.4)),
    (1.409, 0.194, None),  # 5
    (INF, 0.048, None),
    (7.53, 0.553, (1.649, 18.4)),
    (-2.934, 0.246, None),
    (-0.802, 0.271, (1.649, 18.4)),
    (-1.262, 0.08, None),  # 10
    (3.71, 0.445, (1.649, 18.4)),
    (137.878, 0.094, None),
    (1.153, 0.418, (1.649, 18.4)),
    (0.949, 0.6, None),
    (INF, 0.15, (1.508, 64.2)),  # 15
    (INF, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (2.4039, -8.3541e-02, -5.5239e-02, 2.3252e-01, -9.1784e-01, 1.1973e+00, -6.2656e-01, 0.0, 0.0),
    3: (-11.548, -3.0504e-01, 5.1028e-01, -1.1423e+00, 1.1462e+00, -4.6474e-01, -1.9223e-02, 0.0, 0.0),
    4: (-0.28889, -5.1343e-01, 5.6467e-01, -1.6915e+00, 3.1948e+00, -4.6044e+00, 4.5347e+00, -2.0506e+00, 0.0),
    5: (0.2245, -2.5309e-01, -6.0509e-02, 2.5145e-01, -6.4342e-01, 8.2869e-01, -4.082e-01, 0.0, 0.0),
    7: (-32.895, -1.2858e-01, 2.6316e-01, -1.2185e+00, 3.028e+00, -3.752e+00, 1.7331e+00, 0.0, 0.0),
    8: (0.0, -1.6269e-01, 1.3676e-01, -3.9494e-01, 2.5092e-01, 5.2342e-01, -8.2351e-01, 3.3021e-01, 0.0),
    9: (-0.61959, 1.2623e-01, 8.3405e-01, -2.8695e+00, 5.089e+00, -4.5417e+00, 2.0761e+00, -3.9688e-01, 0.0),
    10: (0.0, 2.3463e-01, -6.4574e-01, 1.4718e+00, -1.8682e+00, 1.5227e+00, -6.9118e-01, 1.3378e-01, 0.0),
    11: (1.9054, 4.9065e-01, -1.6219e+00, 2.981e+00, -3.7103e+00, 2.9662e+00, -1.4592e+00, 3.9902e-01, -4.6016e-02),
    12: (90.0, 4.7799e-01, -1.0039e+00, 1.315e+00, -1.244e+00, 7.7568e-01, -2.9969e-01, 6.4765e-02, -5.9389e-03),
    13: (-1.8185, -3.2306e-01, -1.1484e-01, 4.2135e-01, -4.3931e-01, 2.5903e-01, -8.8774e-02, 1.6404e-02, -1.2633e-03),
    14: (-1.0179, -5.5627e-01, 4.1216e-01, -2.5787e-01, 1.2028e-01, -3.7112e-02, 7.0144e-03, -7.3616e-04, 3.294e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-3")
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
