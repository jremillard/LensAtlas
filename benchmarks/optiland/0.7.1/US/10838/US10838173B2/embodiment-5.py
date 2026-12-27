"""US10838173B2/embodiment-5: miniature camera lens, 7 elements, 4.2 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.347, None),  # 1: stop
    (2.238, 0.53, (1.545, 56)),
    (129.041, 0.04, None),
    (2.025, 0.23, (1.645, 22.4)),
    (1.389, 0.42, None),  # 5
    (INF, 0.132, None),
    (-15.077, 0.296, (1.544, 56)),
    (-5.652, 0.04, None),
    (-24.589, 0.815, (1.544, 56)),
    (-4.474, 0.143, None),  # 10
    (-1.382, 0.328, (1.665, 20.4)),
    (-2.257, 0.04, None),
    (1.593, 0.427, (1.544, 56)),
    (3.372, 0.601, None),
    (1.853, 0.375, (1.546, 54.5)),  # 15
    (1.138, 0.55, None),
    (INF, 0.285, (1.517, 64.2)),
    (INF, 0.389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1559, 1.0919e-02, -1.2524e-02, 3.2473e-02, -4.3062e-02, 3.0185e-02, -8.3539e-03, 0.0),
    3: (90.0, -2.7227e-04, 6.3556e-02, -9.9493e-02, 7.2577e-02, -2.2066e-02, 2.9292e-04, 0.0),
    4: (-6.1361, -5.107e-02, 1.0328e-01, -1.4527e-01, 1.1369e-01, -4.558e-02, 5.4037e-03, 0.0),
    5: (-3.9539, 1.8752e-02, -3.2847e-03, 2.9537e-02, -4.5327e-02, 3.275e-02, -9.35e-03, 0.0),
    7: (-90.0, -1.5859e-02, -1.9089e-02, -4.6037e-03, 2.7955e-02, -2.6462e-02, 8.3186e-03, 0.0),
    8: (-90.0, -7.8014e-02, 3.8578e-02, -1.8391e-03, 2.0013e-02, -2.122e-02, 5.2558e-03, 0.0),
    9: (1.6178, -3.2325e-02, -3.8123e-02, 1.0788e-01, -7.5178e-02, 2.3377e-02, -2.7531e-03, 0.0),
    10: (2.3284, -2.296e-02, -1.7494e-01, 2.5976e-01, -1.6307e-01, 4.8033e-02, -5.2392e-03, 0.0),
    11: (-9.6017, -1.9011e-01, 1.7842e-01, -4.779e-02, -2.2058e-02, 1.9994e-02, -5.3736e-03, 5.041e-04),
    12: (-0.30263, -9.9587e-02, 2.1667e-01, -1.7584e-01, 8.1197e-02, -2.0344e-02, 2.5659e-03, -1.2767e-04),
    13: (-13.474, 1.201e-01, -1.0202e-01, 3.4714e-02, -8.5679e-03, 1.3607e-03, -9.3379e-05, 6.7672e-07),
    14: (-0.29606, 9.7245e-02, -9.3221e-02, 3.2941e-02, -7.0203e-03, 9.3745e-04, -7.1995e-05, 2.3715e-06),
    15: (-10.665, -1.3607e-01, 1.9801e-02, 6.0145e-03, -2.3549e-03, 3.2703e-04, -2.1339e-05, 5.4192e-07),
    16: (-4.3278, -1.1433e-01, 3.9075e-02, -1.025e-02, 1.7712e-03, -1.7404e-04, 8.8751e-06, -1.8554e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838173B2/embodiment-5")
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
