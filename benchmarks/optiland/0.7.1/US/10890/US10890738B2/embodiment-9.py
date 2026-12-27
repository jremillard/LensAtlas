"""US10890738B2/embodiment-9: miniature camera lens, 5 elements, 5.11 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.11 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.458, None),  # 1: stop
    (1.439, 0.7, (1.545, 56.1)),
    (68.33, 0.115, None),
    (20.684, 0.22, (1.614, 26)),
    (2.666, 0.214, None),  # 5
    (INF, 0.03, None),
    (-100.0, 0.23, (1.66, 20.4)),
    (5.567, 0.5, None),
    (4.803, 0.361, (1.66, 20.4)),
    (107.293, 1.013, None),  # 10
    (4.476, 0.367, (1.534, 55.9)),
    (2.064, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.535, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.042787, -5.9437e-03, 2.8511e-02, -4.7358e-02, 4.192e-02, -1.1361e-02, 0.0, 0.0),
    3: (0.0, -1.1727e-03, 4.1966e-02, -8.9071e-02, 9.4498e-02, -4.1221e-02, 0.0, 0.0),
    4: (-71.586, -7.3354e-02, 3.8183e-01, -1.0153e+00, 1.4882e+00, -1.1377e+00, 3.43e-01, 0.0),
    5: (-39.09, 1.7107e-01, -1.0199e-01, 1.4583e-01, -2.8564e-02, 4.0691e-02, 0.0, 0.0),
    7: (-12.326, -2.3268e-01, 7.2414e-01, -1.0458e+00, 1.0056e+00, -4.0541e-01, 0.0, 0.0),
    8: (0.0, -1.9162e-01, 5.7969e-01, -6.1505e-01, 3.5653e-01, 1.7471e-02, -8.857e-02, 0.0),
    9: (0.0, -1.3256e-01, 1.4265e-01, -5.7001e-02, 9.339e-03, 6.0775e-04, -5.6494e-04, 0.0),
    10: (-1.0, -1.0478e-01, 1.0431e-01, -3.6797e-02, 1.9275e-02, -9.268e-03, 1.4323e-03, 0.0),
    11: (-3.676, -3.0751e-01, 1.167e-01, -1.8428e-02, 2.7252e-03, -1.0644e-03, 3.4872e-04, -4.7315e-05),
    12: (-2.3447, -2.939e-01, 1.7489e-01, -8.8697e-02, 3.4658e-02, -9.0387e-03, 1.3511e-03, -8.5626e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10890738B2/embodiment-9")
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
