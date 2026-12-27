"""US10782505B2/embodiment-6: miniature camera lens, 6 elements, 6.28 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.28 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.046, 0.241, (1.545, 56)),  # 1
    (1.872, 0.683, None),
    (INF, -0.663, None),  # 3: stop
    (1.678, 1.109, (1.545, 56)),
    (-11.838, 0.205, None),  # 5
    (328.821, 0.218, (1.688, 18.7)),
    (3.334, 0.652, None),
    (19.443, 0.237, (1.544, 56)),
    (3.809, 0.716, None),
    (-11.444, 0.517, (1.688, 18.7)),  # 10
    (-4.076, 0.922, None),
    (-2.871, 0.331, (1.534, 55.9)),
    (-16.225, 0.284, None),
    (INF, 0.104, (1.517, 64.2)),
    (INF, 0.375, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.34199, -1.1303e-03, 8.4947e-03, -5.3916e-03, 2.8217e-03, -8.2679e-04, 0.0, 0.0),
    2: (-0.18522, -6.7632e-03, 1.6796e-02, -1.4034e-02, 8.0651e-03, -2.3334e-03, 1.0529e-05, 0.0),
    3: (-0.36452, -8.5579e-04, -8.2415e-03, 8.395e-03, -2.739e-03, 2.8656e-04, -3.9852e-05, 0.0),
    4: (0.0075498, -5.8966e-03, 4.6422e-03, -9.9749e-03, 6.5804e-03, -2.7466e-03, 3.8996e-04, 0.0),
    5: (-89.361, -1.7471e-02, 2.4316e-02, -1.3728e-02, 3.541e-03, -3.7269e-04, 1.872e-04, 0.0),
    6: (-65.735, -1.004e-01, 2.4177e-01, -2.0584e-01, 1.0457e-01, -3.1461e-02, 4.4118e-03, 0.0),
    7: (-36.296, 3.195e-02, 1.2319e-01, -1.8414e-02, -2.8125e-02, 2.5556e-02, 4.9333e-05, 0.0),
    8: (2.2728, -1.0135e-01, 2.1107e-01, -1.0963e-01, 9.936e-03, 1.7766e-02, -6.7998e-03, 4.2625e-06),
    9: (-30.197, -9.0897e-03, 1.2229e-01, -3.8286e-02, -3.4077e-02, 3.5805e-02, -1.0202e-02, 0.0),
    10: (37.43, -5.4644e-02, -3.7945e-02, 4.6558e-02, -4.9034e-02, 2.2471e-02, -5.5561e-03, 0.0),
    11: (4.4079, -3.1504e-02, -2.0298e-02, 1.7252e-02, -1.1117e-02, 2.946e-03, -4.2598e-04, -7.8076e-06),
    12: (-8.0948, -1.1999e-01, 3.4002e-02, 6.4776e-03, -9.7858e-03, 3.673e-03, -5.9083e-04, 0.0),
    13: (-26.636, -1.064e-01, 3.1984e-02, -4.0751e-03, -1.7403e-03, 8.7516e-04, -1.6596e-04, -3.137e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782505B2/embodiment-6")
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
