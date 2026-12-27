"""US8817385B2/embodiment-3: miniature camera lens, 5 elements, 3.3 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.3 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.174, None),  # 1: stop
    (1.339, 0.573, (1.544, 55.9)),
    (9.23, 0.193, None),
    (-30.769, 0.24, (1.65, 21.4)),
    (3.265, 0.082, None),  # 5
    (12.471, 0.488, (1.535, 56.3)),
    (-1.24, 0.163, None),
    (-0.781, 0.26, (1.65, 21.4)),
    (-0.917, 0.16, None),
    (-4.537, 0.985, (1.535, 56.3)),  # 10
    (1.944, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0881, -8.481e-02, 2.375e-01, -1.1289e+00, 1.6792e+00, -5.0563e-01, -1.114e+00, 0.0),
    3: (-30.0, -9.0064e-02, -3.0391e-03, -5.141e-02, -4.2111e-01, -3.1042e-01, 1.8819e-01, 0.0),
    4: (-1.0, -4.5195e-01, 3.5623e-01, -4.3621e-01, -4.825e-01, -5.3289e-01, 6.8644e-01, 0.0),
    5: (-23.635, -4.0308e-01, 5.4841e-01, -4.1073e-01, -1.1316e-01, -1.5801e-02, -6.5271e-02, 0.0),
    6: (3.0, -2.1844e-01, 6.7512e-02, 6.0942e-01, -3.7456e-01, -1.7093e+00, 2.907e+00, -1.7735e+00),
    7: (0.13722, 1.4777e-01, 3.1618e-03, -4.2953e-02, 2.7273e-01, -4.4932e-01, 9.1706e-02, 6.8558e-02),
    8: (-1.9632, 2.9873e-01, -4.5005e-01, 7.84e-01, -9.5897e-01, 1.8208e-01, 3.2422e-01, -4.8794e-01),
    9: (-0.97034, 2.9109e-01, -2.288e-01, 2.3054e-01, 7.465e-02, -1.9347e-01, -1.5166e-01, 1.6081e-01),
    10: (-12.941, -3.3396e-01, 1.0374e-01, -2.4117e-02, -1.8644e-02, 1.6144e-02, -5.4966e-03, -2.7688e-02),
    11: (-10.654, -1.0505e-01, 5.3242e-02, -2.417e-02, 6.3352e-03, -9.1865e-04, 2.6827e-05, 5.9862e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817385B2/embodiment-3")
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
