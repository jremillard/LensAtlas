"""US9086559B2/embodiment-3: miniature camera lens, 5 elements, 2.49 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.49 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.457, 0.489, (1.535, 56.3)),  # 1
    (4.994, 0.129, None),
    (INF, 0.124, None),  # 3: stop
    (-1.603, 0.286, (1.53, 55.8)),
    (-1.317, 0.03, None),  # 5
    (-1.828, 0.255, (1.544, 55.9)),
    (-1.868, 0.377, None),
    (-0.937, 0.511, (1.535, 56.3)),
    (-0.713, 0.03, None),
    (1.208, 0.46, (1.543, 56.5)),  # 10
    (0.683, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.444, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.9778, -4.0122e-03, 1.0242e-01, -2.5968e-01, 1.4186e-01, 5.1578e-01, -8.4205e-01, 0.0),
    2: (-1.1596, 1.0049e-01, -5.5145e-01, 1.7246e+00, -4.8721e+00, 6.6521e+00, -3.7821e+00, 0.0),
    4: (-10.141, -3.2919e-01, 4.6193e-01, -4.5979e+00, 1.0211e+01, -1.4236e+01, 7.866e+00, 0.0),
    5: (-9.0299, -2.4063e-01, 3.6924e-01, -1.0499e+00, 1.5997e+00, -1.3744e+00, 5.3086e-01, 0.0),
    6: (-0.22525, -1.3806e-01, 1.979e-01, 1.0913e-01, -2.0316e-01, 2.8623e-01, -6.4012e-02, 0.0),
    7: (-12.112, -4.6796e-01, 1.0109e+00, -1.0761e+00, 4.5082e-01, -5.3561e-02, 0.0, 0.0),
    8: (-4.9779, -3.3974e-01, 1.2238e+00, -1.7491e+00, 1.4656e+00, -7.8852e-01, 2.6809e-01, -4.5768e-02),
    9: (-2.945, -3.6551e-01, 6.7104e-01, -7.7715e-01, 6.0636e-01, -2.6553e-01, 6.021e-02, -5.018e-03),
    10: (-2.4702, -2.1517e-01, 6.9679e-02, -1.2351e-02, 2.8121e-03, -8.0906e-04, 1.3292e-04, -9.3371e-06),
    11: (-3.4152, -1.2018e-01, 4.1493e-02, -9.7807e-03, 1.1936e-03, -2.5404e-05, -1.2871e-05, 7.4377e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9086559B2/embodiment-3")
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
