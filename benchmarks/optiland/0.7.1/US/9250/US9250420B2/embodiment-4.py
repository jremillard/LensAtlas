"""US9250420B2/embodiment-4: miniature camera lens, 5 elements, 2.88 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.147, None),  # 1: stop
    (1.164, 0.274, (1.544, 55.9)),
    (1.978, 0.24, None),
    (-12.754, 0.317, (1.544, 55.9)),
    (-1.837, 0.031, None),  # 5
    (4.263, 0.23, (1.64, 23.3)),
    (2.01, 0.492, None),
    (-0.808, 0.442, (1.544, 55.9)),
    (-0.703, 0.03, None),
    (1.892, 0.576, (1.64, 23.3)),  # 10
    (1.026, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.72132, -1.2348e-02, 7.2674e-01, -5.0681e+00, 1.4368e+01, -1.6605e+01, 3.891e-01, 0.0),
    3: (-0.99337, 8.1363e-02, -1.6267e+00, 1.2e+01, -5.4253e+01, 1.1638e+02, -9.7972e+01, 0.0),
    4: (-3.6925, -9.9571e-02, 9.4187e-01, -1.3656e+01, 8.4672e+01, -2.8735e+02, 4.9925e+02, -3.347e+02),
    5: (-7.5049, -1.8577e-01, 1.7433e-01, -6.1318e+00, 3.3792e+01, -7.7626e+01, 7.4266e+01, -1.3451e+01),
    6: (-16.514, -1.6404e-01, -4.4543e-01, -3.8892e+00, 2.5424e+01, -6.5027e+01, 8.0159e+01, -4.2062e+01),
    7: (-7.117, -4.4855e-02, -1.9403e-01, -7.7999e-01, 3.908e+00, -6.74e+00, 5.2809e+00, -1.5639e+00),
    8: (-4.1053, -4.6473e-01, 7.992e-01, -5.1797e-02, -1.6229e+00, 2.7231e+00, -1.813e+00, 4.2913e-01),
    9: (-1.7163, -1.6428e-01, 3.4259e-01, -4.8812e-01, 5.3472e-01, -1.6593e-01, -5.9531e-02, 2.8786e-02),
    10: (-25.925, -1.3699e-02, -3.7624e-02, 3.3676e-02, -1.2732e-02, 2.5396e-03, -2.5824e-04, 1.0299e-05),
    11: (-8.2654, -8.1678e-02, 4.672e-02, -2.5102e-02, 9.0087e-03, -1.9123e-03, 2.1647e-04, -1.0081e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9250420B2/embodiment-4")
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
