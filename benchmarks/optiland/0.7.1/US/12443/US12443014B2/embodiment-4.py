"""US12443014B2/embodiment-4: telephoto lens, 5 elements, 18.73 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 18.73 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.6831, 1.05, (1.544, 56)),  # 1
    (3.9804, 1.136, None),
    (INF, -0.79, None),  # 3: stop
    (12.6566, 1.078, (1.544, 56)),
    (-7.2697, 0.246, None),  # 5
    (-8.2351, 0.85, (1.639, 23.5)),
    (10.6343, 0.06, None),
    (2.3147, 0.45, (1.639, 23.5)),
    (2.189, 0.214, None),
    (3.3434, 0.426, (1.68, 18.2)),  # 10
    (4.0003, 1.702, None),
    (INF, 0.73, None),
    (INF, 13.0, (1.517, 64.2)),
    (INF, 1.286, None),
    (INF, 0.333, (1.516, 64.1)),  # 15
    (INF, 0.052, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.170779, -1.87668e-03, -3.9998e-05, -3.69751e-06, -2.3346e-07, -2.94377e-08, 0.0, 0.0),
    2: (-3.19734, 3.35215e-04, -1.0414e-04, -5.30168e-06, -4.55364e-08, 5.57749e-09, 1.1881e-10, 8.57384e-11),
    4: (-1.36499, 1.07638e-03, 2.29053e-04, 4.84755e-06, -3.42816e-07, -2.77691e-08, 3.40887e-09, -2.94802e-10),
    5: (-1.0, 9.03259e-03, 5.91699e-05, 2.72902e-06, -6.36057e-07, -1.28037e-07, 3.51865e-09, 0.0),
    6: (-1.0, 8.66988e-03, -6.59027e-05, -2.89311e-05, -6.44945e-07, 1.36614e-07, 1.83741e-08, -1.32116e-09),
    7: (-30.5189, 4.86325e-03, -1.16156e-04, 4.09819e-05, -6.08145e-06, -7.16952e-08, 1.64973e-07, -1.18714e-08),
    8: (-1.65296, -3.44471e-03, -1.83282e-05, -4.04084e-05, -9.44538e-06, 1.00223e-07, 1.64093e-07, -1.18919e-08),
    9: (-1.69337, -5.63871e-03, 3.31559e-04, -2.90345e-05, 1.41182e-06, -2.33841e-07, -1.87407e-07, 1.91962e-08),
    10: (0.206245, -1.29021e-03, -9.08271e-04, -1.43779e-05, 5.92268e-06, -1.4595e-07, 1.1002e-07, -2.53349e-08),
    11: (0.895779, 5.15989e-03, -1.41253e-03, -1.10817e-04, 3.12219e-06, 2.6197e-06, 1.00846e-07, -4.69579e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12443014B2/embodiment-4")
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
