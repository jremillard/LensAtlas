"""US9244251B2/embodiment-4: miniature camera lens, 4 elements, 1.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (249.511, 0.5, (1.531, 55.8)),  # 1
    (-19.875, 0.45, None),
    (INF, 0.23, None),  # 3: stop
    (-3.97, 0.48, (1.531, 55.8)),
    (-1.309, 0.05, None),  # 5
    (-1.441, 0.9, (1.531, 55.8)),
    (-0.701, 0.01, None),
    (1.51, 0.45, (1.6375, 23)),
    (0.713, 0.34, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.81, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.40899e-01, -8.49158e-02, 4.39782e-02, -1.14493e-02, 1.37244e-03, -9.1657e-05),
    2: (0.0, 2.54633e-01, -4.10011e-01, 5.14399e-01, -3.92954e-01, 1.59184e-01, -2.64859e-02),
    4: (0.0, -4.16636e-01, -2.04682e-01, -2.15252e+00, 5.63511e+00, -8.3796e-01, -9.18045e-02),
    5: (0.0, 5.48837e-02, 5.46518e-02, -7.43848e-01, 5.19333e-01, 0.0, 0.0),
    6: (0.0, 4.17881e-01, -1.29133e-01, 3.10844e-02, -7.38627e-04, 0.0, 0.0),
    7: (-0.8654, 4.15074e-01, -6.18869e-01, 4.91068e-01, 7.33423e-03, -1.33472e-01, 3.71286e-02),
    8: (0.0, -2.61629e-01, -5.27086e-02, 6.00552e-02, -2.05276e-02, 0.0, 0.0),
    9: (-3.9093, -8.49719e-02, -1.27476e-02, 2.32269e-02, -1.00753e-02, 1.90186e-03, -1.39e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244251B2/embodiment-4")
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
