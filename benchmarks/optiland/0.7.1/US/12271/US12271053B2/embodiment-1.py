"""US12271053B2/embodiment-1: camera lens, 4 elements, 4.86 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.86 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.6058, 0.7, (1.508, 64.2)),  # 1
    (2.3808, 0.902, None),
    (2.6079, 2.324, (1.787, 46.6)),
    (89.2857, 0.103, None),
    (INF, 0.735, None),  # 5: stop
    (-4.18, 1.9, (1.641, 19.5)),
    (-1.9761, 0.05, None),
    (2.6145, 0.43, (1.594, 25.6)),
    (1.5272, 1.0, None),
    (INF, 0.7, (1.508, 64.2)),  # 10
    (INF, 1.835, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (2.70927, -3.03515912e-04, -7.70774452e-02, 1.66351892e-01, -2.19156498e-01, 1.57740996e-01, -5.89056183e-02, 8.70102697e-03),
    7: (-4.84371, -2.49188249e-02, 1.13036945e-02, -7.9078135e-03, 2.79027516e-03, -4.29043639e-04, 1.65835761e-07, 4.79718011e-06),
    8: (-16.6867, -2.1376164e-02, 2.14441419e-02, -1.37983899e-02, 5.26535084e-03, -1.15845137e-03, 1.35115999e-04, -6.39813441e-06),
    9: (-6.46819, -3.26434593e-02, 2.51554262e-02, -1.31314362e-02, 4.32691142e-03, -8.50580115e-04, 9.02012967e-05, -3.91671513e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12271053B2/embodiment-1")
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
