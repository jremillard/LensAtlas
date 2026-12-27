"""US10247920B1/embodiment-3: miniature camera lens, 7 elements, 3.805 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.805 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.04, None),  # 1: stop
    (42.1267, 0.428, (1.6713, 19.24)),
    (15.8262, 0.168, None),
    (2.0181, 0.602, (1.5445, 55.99)),
    (-7.0025, 0.03, None),  # 5
    (5.6838, 0.214, (1.6713, 19.24)),
    (3.7379, 0.705, None),
    (20.1911, 0.299, (1.6713, 19.24)),
    (3.6022, 0.143, None),
    (-6.7631, 0.536, (1.9108, 35.25)),  # 10
    (-1.6126, 0.02, None),
    (-3.5399, 0.66, (1.5388, 56.07)),
    (23.7188, 0.081, None),
    (3.8294, 0.469, (1.9108, 35.25)),
    (1.7138, 0.397, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-93.708, -5.6566e-02, -1.0987e-03, 7.6015e-02, -2.053e-01, 2.9466e-01, -2.1849e-01, 6.508e-02),
    3: (-99.543, -9.6186e-02, 9.9371e-02, -2.0398e-01, 4.493e-01, -6.1437e-01, 4.3747e-01, -1.2714e-01),
    4: (-8.2298, 7.6695e-02, -3.4996e-02, -3.1881e-02, 7.0551e-02, -2.4218e-02, -4.3088e-02, 8.1444e-03),
    5: (-16.651, -3.6608e-02, -2.0856e-01, 5.4822e-01, -4.5581e-01, 1.4503e-01, -1.3187e-01, 8.0596e-02),
    6: (0.0, -8.206e-02, -2.4124e-01, 6.1767e-01, -4.2639e-01, 1.8469e-01, -2.8237e-01, 1.7072e-01),
    7: (0.0, -6.0792e-02, -1.0352e-01, 1.3697e-01, 4.1609e-02, -3.0164e-02, -1.5417e-01, 1.0295e-01),
    8: (84.755, -1.2044e-01, -2.304e-02, -3.6042e-02, 2.8775e-02, 2.3962e-02, -3.7369e-02, 7.0825e-03),
    9: (5.5483, -1.2205e-01, 6.4662e-03, 1.4023e-03, -2.6734e-04, 1.5886e-03, -1.0948e-03, -3.0224e-06),
    10: (4.6977, 1.265e-02, 2.2174e-02, -9.3466e-03, -3.7283e-04, 8.4542e-04, -1.9521e-05, -1.0892e-04),
    11: (-6.8979, -5.3973e-02, 3.0975e-02, -9.0558e-04, -4.846e-04, -1.0707e-04, -2.3062e-05, 6.4241e-06),
    12: (-78.279, -6.5514e-02, 2.0833e-03, 9.9652e-04, 1.5555e-04, 1.8615e-04, 5.5941e-05, 1.2915e-05),
    13: (84.417, 5.2147e-04, -1.5142e-04, -5.7071e-05, 1.9466e-06, 6.3576e-07, -4.9683e-08, -1.6595e-08),
    14: (-99.622, -2.5544e-03, -4.7667e-04, 5.2629e-05, 9.7417e-06, 1.2067e-07, -1.2338e-07, -4.1702e-09),
    15: (-14.691, -2.073e-02, 2.5984e-03, -2.5429e-04, -2.1202e-06, 9.8692e-07, 1.9527e-07, -1.876e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247920B1/embodiment-3")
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
