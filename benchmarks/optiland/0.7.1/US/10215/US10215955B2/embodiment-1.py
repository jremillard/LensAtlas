"""US10215955B2/embodiment-1: wide-angle lens, 5 elements, 2.79 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.79 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.168, None),  # 1: stop
    (1.459, 0.394, (1.545, 56)),
    (3.699, 0.288, None),
    (-6.096, 0.339, (1.544, 55.9)),
    (-1.771, 0.042, None),  # 5
    (-4.224, 0.32, (1.66, 20.4)),
    (INF, 0.227, None),
    (-1.436, 0.814, (1.559, 40.4)),
    (-0.615, 0.035, None),
    (3.645, 0.465, (1.614, 26)),  # 10
    (0.699, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.339, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2898, -1.922e-02, 1.4884e-01, -8.3338e-01, 1.731e+00, -1.6128e+00, 0.0, 0.0),
    3: (-27.421, 5.3533e-02, -3.8619e-01, 1.0182e+00, -2.8559e+00, 2.5676e+00, -6.0195e-01, 0.0),
    4: (18.522, -1.673e-01, -2.7004e-01, -1.8739e+00, 1.5237e+01, -5.589e+01, 8.9817e+01, -4.9761e+01),
    5: (-37.557, -1.0218e+00, 2.4336e+00, -5.3482e+00, 8.4944e+00, -1.2297e+01, 1.3494e+01, -5.4809e+00),
    6: (-3.4667, -4.1348e-01, 5.5888e-01, -1.4416e-01, -2.3618e+00, 4.3391e+00, -2.465e+00, 0.0),
    7: (-1.0, -2.621e-01, 5.2753e-01, -8.1134e-01, 7.6479e-01, -3.666e-01, 6.9962e-02, 0.0),
    8: (-3.5967, -3.2999e-01, 6.0831e-01, -5.6504e-01, 6.7543e-01, -5.9158e-01, 2.5532e-01, -4.1946e-02),
    9: (-3.3415, -2.9703e-01, 3.3527e-01, -2.9458e-01, 2.0953e-01, -7.4724e-02, 9.6869e-03, 0.0),
    10: (1.0731, -4.2583e-02, -2.8212e-02, 1.3663e-02, -3.1681e-03, 4.3482e-04, -2.8111e-05, 0.0),
    11: (-6.0671, -2.9621e-02, -2.4451e-03, 2.7061e-03, -9.8673e-04, 1.9064e-04, -1.8813e-05, 6.9575e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215955B2/embodiment-1")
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
