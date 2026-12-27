"""US11237360B2/embodiment-3: wide-angle lens, 6 elements, 2.35 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.35 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.902, 0.2, (1.544, 56.1)),  # 1
    (1.515, 0.475, None),
    (1.913, 0.639, (1.544, 56)),
    (-4.218, -0.048, None),
    (INF, 0.399, None),  # 5: stop
    (3.359, 0.2, (1.688, 18.7)),
    (2.152, 0.084, None),
    (6.105, 1.128, (1.514, 56.8)),
    (4.488, 0.148, None),
    (2.767, 0.797, (1.544, 56)),  # 10
    (-1.347, 0.1, None),
    (1.558, 0.477, (1.688, 18.7)),
    (0.795, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.594, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-21.588, 1.3775e-01, -2.0573e-01, 1.4813e-01, -6.5198e-02, 1.6233e-02, 1.7425e-03, 0.0, 0.0, 0.0),
    2: (-14.68, 7.0004e-01, -1.0629e+00, 1.5146e+00, -1.5561e+00, 9.5826e-01, -2.2163e-01, 0.0, 0.0, 0.0),
    3: (1.7138, 1.5497e-02, 6.9164e-02, -3.3887e-01, 8.7699e-01, -1.0874e+00, 6.0873e-01, 0.0, 0.0, 0.0),
    4: (15.239, -1.4712e-02, 1.2257e-01, -3.8165e-01, 1.2056e+00, -1.7464e+00, 1.1542e+00, -1.2613e-03, 0.0, 0.0),
    6: (-53.433, -5.2725e-02, -3.4078e-01, 8.1428e-01, -1.5454e+00, 1.638e+00, -7.5058e-01, 0.0, 0.0, 0.0),
    7: (0.20562, -2.3794e-01, 2.1614e-01, -2.6656e-01, 2.2453e-01, -1.0241e-01, 1.9245e-02, 0.0, 0.0, 0.0),
    8: (-21.215, -9.3162e-02, 2.4396e-01, -2.8503e-01, 1.8675e-01, -6.9619e-02, 1.4031e-02, 0.0, 0.0, 0.0),
    9: (-78.231, -1.368e-01, 3.4611e-02, -1.2983e-01, 1.3753e-01, -6.441e-02, 1.4578e-02, -1.2738e-03, 0.0, 0.0),
    10: (-1.2347, -5.7629e-02, 1.0687e-01, -1.753e-01, 1.7089e-01, -1.3336e-01, 7.2857e-02, -2.4694e-02, 4.5695e-03, -3.4773e-04),
    11: (-0.61481, 2.2547e-01, -1.2223e-01, 2.4506e-01, -2.9856e-01, 1.8658e-01, -6.5938e-02, 1.3131e-02, -1.3287e-03, 5.0044e-05),
    12: (-0.80341, -2.5022e-01, 1.3503e-01, -1.1152e-01, 7.5367e-02, -3.2188e-02, 7.9817e-03, -1.1011e-03, 7.7837e-05, -2.1894e-06),
    13: (-2.9933, -1.2453e-01, 6.5715e-02, -3.06e-02, 1.1967e-02, -3.5205e-03, 6.9682e-04, -8.5627e-05, 5.8568e-06, -1.6973e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237360B2/embodiment-3")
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
