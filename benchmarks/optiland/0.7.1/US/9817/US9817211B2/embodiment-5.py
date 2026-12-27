"""US9817211B2/embodiment-5: miniature camera lens, 4 elements, 1.278 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 1.278 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.028, None),  # 1
    (INF, -0.028, None),  # 2: stop
    (0.946, 0.3, (1.544, 56)),
    (-1.658, 0.046, None),
    (-4.611, 0.17, (1.634, 23.9)),  # 5
    (1.883, 0.105, None),
    (-0.937, 0.292, (1.544, 56)),
    (-0.339, 0.02, None),
    (0.809, 0.17, (1.544, 56)),
    (0.307, 0.46, None),  # 10
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-3.1006, -3.3639e-01, 1.2822e+01, -5.0103e+02, 7.574e+03, -5.8637e+04, 1.7412e+05, 0.0),
    4: (-5.0371, -1.6243e+00, -7.1668e+00, 8.0763e+01, 2.3102e+01, -6.2883e+03, 3.1344e+04, 0.0),
    5: (-648.59, -2.1517e+00, -2.5841e+00, 1.3858e+02, -1.2824e+03, 6.3984e+03, -8.1839e+03, 0.0),
    6: (15.981, 2.0951e-01, -1.9888e+01, 2.7874e+02, -2.5059e+03, 1.1804e+04, -2.2e+04, 0.0),
    7: (0.1267, 3.1277e+00, -4.2017e+01, 4.7364e+02, -2.8125e+03, 1.0734e+04, -2.065e+04, 7.0938e+03),
    8: (-5.0748, -4.4952e+00, 5.1336e+01, -6.2107e+02, 5.713e+03, -3.1403e+04, 9.9514e+04, -1.3477e+05),
    9: (-4.4007, -2.8762e+00, -2.1357e+00, 9.7491e+01, -5.4995e+02, 1.4798e+03, -1.9389e+03, 9.9149e+02),
    10: (-4.7054, -1.9584e+00, 5.8741e+00, -1.1064e+01, 3.5912e+00, 2.4618e+01, -4.5361e+01, 2.5929e+01),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9817211B2/embodiment-5")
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
