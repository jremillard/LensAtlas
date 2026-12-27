"""US9983388B2/embodiment-6: miniature camera lens, 5 elements, 2.752 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.752 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.931224926, 6.82, (1.565, 58)),  # 1
    (2.01645035, 6.489, None),
    (INF, 0.193, None),  # 3: stop
    (6.082300263, 3.958, (1.565, 58)),
    (-2.737269691, 0.474, None),  # 5
    (5.360905451, 0.826, (1.661, 20.4)),
    (1.633522147, 0.362, None),
    (4.661456426, 2.532, (1.565, 58)),
    (-8.019288569, 0.05, None),
    (4.822492832, 1.16, (1.565, 58)),  # 10
    (28.42068623, 0.8, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.465, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.727666, 5.963398e-05, 8.132779e-08, -4.322478e-08, 2.620712e-10),
    2: (-0.6758088, 5.928145e-04, -1.805278e-04, 1.343757e-05, -3.271241e-06),
    4: (-2.334358, 1.494787e-04, -2.842934e-04, 3.454144e-05, -5.337136e-06),
    5: (-4.370859, -1.512831e-03, -3.146138e-04, 2.282716e-05, -1.536237e-06),
    6: (-33.08784, -6.712062e-03, 2.68774e-04, -4.248604e-05, 2.477112e-06),
    7: (-3.673159, 1.476895e-03, -7.485485e-05, 1.999054e-06, -8.00938e-07),
    8: (-1.545853, 4.317791e-03, -1.006827e-04, -3.508732e-05, 2.234766e-06),
    9: (1.181958, -1.502626e-04, 3.186718e-05, -1.951602e-05, 2.520988e-06),
    10: (-0.3296472, -4.195235e-03, 1.110697e-03, 1.566254e-05, -5.421029e-06),
    11: (-50.0, 3.768893e-03, 1.660387e-03, 5.667604e-05, 5.265526e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9983388B2/embodiment-6")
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
