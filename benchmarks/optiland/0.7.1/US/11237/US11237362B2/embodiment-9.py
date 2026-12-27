"""US11237362B2/embodiment-9: wide-angle lens, 4 elements, 0.9 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.9 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.271, 0.268, (1.57, 57)),  # 1
    (1.118, 0.201, None),
    (INF, 0.152, None),  # 3: stop
    (-2.256, 0.418, (1.57, 57)),
    (-4.049, 0.109, None),  # 5
    (0.64, 1.007, (1.57, 57)),
    (-0.407, -0.411, None),
    (INF, 0.496, None),
    (-0.256, 0.25, (1.7, 17.5)),
    (-0.485, 0.43, None),  # 10
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.418, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-86.28, 2.1226e+00, -1.105e+01, 7.6285e+01, -4.2838e+02, 1.7264e+03, -4.6152e+03, 7.6984e+03, -7.1607e+03, 2.8019e+03),
    2: (0.029138, 2.8184e+00, 5.1123e+01, -1.3363e+03, 9.4641e+03, 2.4177e+05, -5.8701e+06, 5.307e+07, -2.2002e+08, 3.4231e+08),
    4: (0.051488, -7.7556e-01, 3.1608e+01, -1.1128e+03, 2.6832e+04, -4.1124e+05, 3.9181e+06, -2.2342e+07, 6.9245e+07, -8.9048e+07),
    5: (2.1986, -4.617e+00, 3.5666e+01, -2.4626e+02, 7.3249e+02, 3.8022e+03, -4.7441e+04, 1.998e+05, -4.0103e+05, 3.1883e+05),
    6: (-11.207, 9.3653e-01, -1.0402e+01, 7.6095e+01, -3.8165e+02, 1.3064e+03, -2.9706e+03, 4.2731e+03, -3.5076e+03, 1.2462e+03),
    7: (-5.2598, -2.8455e+00, 3.5619e+01, -2.888e+02, 1.3933e+03, -4.1221e+03, 7.5731e+03, -8.4079e+03, 5.1465e+03, -1.3274e+03),
    9: (-2.2837, 1.3408e-01, 1.2302e+01, -1.5162e+02, 8.87e+02, -2.952e+03, 5.8718e+03, -6.8888e+03, 4.3677e+03, -1.1411e+03),
    10: (-1.1872, 2.1406e+00, -2.3561e+00, -1.4883e+01, 1.2148e+02, -4.1091e+02, 7.7281e+02, -8.4035e+02, 4.9504e+02, -1.2228e+02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237362B2/embodiment-9")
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
