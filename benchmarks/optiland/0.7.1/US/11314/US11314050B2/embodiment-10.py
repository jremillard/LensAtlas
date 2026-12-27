"""US11314050B2/embodiment-10: miniature camera lens, 8 elements, 5.72 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.72 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.844, None),  # 1: stop
    (2.445, 0.386, (1.545, 56.1)),
    (2.744, 0.084, None),
    (2.706, 0.865, (1.544, 56)),
    (13.577, 0.039, None),  # 5
    (14.169, 0.201, (1.66, 20.4)),
    (5.466, 0.346, None),
    (INF, 0.181, None),
    (9.97, 0.346, (1.679, 18.4)),
    (5.91, 0.083, None),  # 10
    (15.883, 0.616, (1.544, 56)),
    (-25.166, 0.424, None),
    (60.496, 0.542, (1.562, 44.6)),
    (-12.003, 0.196, None),
    (4.529, 0.572, (1.562, 44.6)),  # 15
    (-56.116, 0.44, None),
    (-10.012, 0.501, (1.544, 56)),
    (2.678, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.555, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.52842, 1.2124e-02, -1.8345e-02, 1.9477e-02, -1.1387e-02, 3.7248e-03, -6.0339e-04, 3.5261e-05, 0.0, 0.0),
    3: (-0.18831, 2.7068e-02, -5.8215e-02, 5.812e-02, -3.5615e-02, 1.2858e-02, -2.3953e-03, 1.7323e-04, 0.0, 0.0),
    4: (0.024101, 2.6756e-02, -5.298e-02, 5.4303e-02, -3.4819e-02, 1.3195e-02, -2.64e-03, 2.1609e-04, 0.0, 0.0),
    5: (-26.045, -2.6191e-02, 3.7484e-02, -3.7351e-02, 2.3436e-02, -8.541e-03, 1.6491e-03, -1.2761e-04, 0.0, 0.0),
    6: (49.631, -4.5547e-02, 7.4578e-02, -7.7054e-02, 5.3776e-02, -2.2423e-02, 5.0395e-03, -4.6565e-04, 0.0, 0.0),
    7: (7.0418, -2.6192e-02, 5.3498e-02, -6.2683e-02, 4.9386e-02, -2.2964e-02, 5.5782e-03, -5.2375e-04, 0.0, 0.0),
    9: (-57.273, -5.1074e-02, 5.0927e-02, -8.4256e-02, 6.9584e-02, -3.4194e-02, 9.0841e-03, -9.6747e-04, 0.0, 0.0),
    10: (-40.888, -6.0479e-02, 8.2757e-02, -1.0545e-01, 7.3822e-02, -3.0221e-02, 6.1145e-03, -1.2414e-05, -1.949e-04, 2.123e-05),
    11: (-99.0, -7.6504e-02, 9.1098e-02, -8.6447e-02, 5.1025e-02, -1.5929e-02, 1.0332e-03, 8.8375e-04, -2.5501e-04, 2.1343e-05),
    12: (15.723, -3.5651e-02, -2.5262e-03, 1.0972e-02, -1.0443e-02, 5.7042e-03, -1.5605e-03, 1.2444e-04, 2.1436e-05, -3.1508e-06),
    13: (73.041, -2.1057e-02, 2.4249e-02, -3.7517e-02, 3.1611e-02, -1.724e-02, 5.9918e-03, -1.2592e-03, 1.4317e-04, -6.6699e-06),
    14: (-82.931, -6.0127e-02, 1.2408e-02, 8.596e-03, -9.2482e-03, 3.7602e-03, -8.1769e-04, 1.0037e-04, -6.5787e-06, 1.7941e-07),
    15: (0.07559, -3.2409e-02, -3.0029e-02, 1.8953e-02, -5.4856e-03, 7.4636e-04, -4.0355e-05, 1.071e-06, -1.9346e-07, 1.3564e-08),
    16: (-99.0, 6.517e-02, -7.8366e-02, 3.4447e-02, -8.8871e-03, 1.3955e-03, -1.2785e-04, 5.8516e-06, -5.3679e-08, -3.3607e-09),
    17: (1.6318, -5.0388e-02, -1.0355e-02, 9.249e-03, -2.1967e-03, 2.833e-04, -2.2323e-05, 1.0814e-06, -2.9797e-08, 3.5886e-10),
    18: (-0.736, -9.7127e-02, 2.7965e-02, -6.0303e-03, 9.4704e-04, -1.0708e-04, 8.3262e-06, -4.166e-07, 1.1994e-08, -1.504e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314050B2/embodiment-10")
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
