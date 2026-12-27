"""US10698178B2/embodiment-7: miniature camera lens, 6 elements, 6.71 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.71 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.198, 0.2, (1.66, 20.4)),  # 1
    (6.113, 0.602, None),
    (INF, -0.502, None),  # 3: stop
    (1.844, 0.889, (1.544, 56)),
    (-12.021, 0.035, None),  # 5
    (-44.955, 0.2, (1.639, 23.3)),
    (3.376, 0.396, None),
    (INF, 1.456, None),
    (-8.722, 0.267, (1.566, 37.4)),
    (15.785, 0.392, None),  # 10
    (-57.023, 1.088, (1.66, 20.4)),
    (-2.355, 0.051, None),
    (-1.916, 0.3, (1.582, 30.2)),
    (100.0, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.718, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (2.1593, 9.5386e-03, -1.5498e-02, 2.0999e-03, 4.1227e-03, -1.2533e-03, 0.0, 0.0, 0.0, 0.0),
    2: (-5.8624, 1.5246e-02, -3.5337e-02, 1.8713e-02, -2.4223e-04, -1.047e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.40175, 8.8646e-03, -2.5168e-02, 2.5174e-02, -1.5083e-02, 7.3138e-03, -1.7202e-03, 0.0, 0.0, 0.0),
    5: (-88.454, -1.1166e-01, 2.5298e-01, -3.1788e-01, 2.4383e-01, -1.0913e-01, 2.5124e-02, -2.0945e-03, 0.0, 0.0),
    6: (90.0, -1.1135e-01, 2.7708e-01, -3.3504e-01, 2.4059e-01, -9.7347e-02, 1.7421e-02, 0.0, 0.0, 0.0),
    7: (-30.009, 9.4349e-02, -3.1709e-02, 2.4892e-02, -2.3157e-02, 1.0126e-02, 4.6248e-04, 0.0, 0.0, 0.0),
    9: (-90.0, 5.677e-02, 5.6817e-02, -2.0685e-01, 2.1538e-01, -1.1808e-01, 2.4197e-02, 0.0, 0.0, 0.0),
    10: (36.871, 7.6006e-02, 1.1303e-01, -2.5607e-01, 2.3239e-01, -1.0371e-01, 1.7911e-02, 0.0, 0.0, 0.0),
    11: (-90.0, -7.3861e-02, 5.3921e-02, -1.009e-01, 7.3177e-02, 2.7404e-02, -1.3898e-01, 1.5193e-01, -6.9939e-02, 1.1593e-02),
    12: (-0.36247, 1.8017e-01, -5.4311e-01, 7.9471e-01, -6.7987e-01, 3.7501e-01, -1.4283e-01, 3.8285e-02, -6.5158e-03, 5.093e-04),
    13: (-2.4587, 2.7362e-01, -7.9764e-01, 1.1841e+00, -9.903e-01, 5.0722e-01, -1.6291e-01, 3.2099e-02, -3.5525e-03, 1.6895e-04),
    14: (-90.0, 1.3236e-02, -1.2807e-01, 1.919e-01, -1.6242e-01, 8.7378e-02, -3.0426e-02, 6.5713e-03, -7.9136e-04, 4.0219e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698178B2/embodiment-7")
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
