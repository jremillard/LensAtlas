"""US10191252B2/embodiment-4: miniature camera lens, 7 elements, 4.45 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.45 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.403, None),  # 1: stop
    (1.667, 0.677, (1.515, 56.5)),
    (24.905, 0.051, None),
    (24.791, 0.25, (1.639, 23.3)),
    (4.951, 0.369, None),  # 5
    (-7.963, 0.519, (1.559, 40.4)),
    (-1.126, 0.02, (1.485, 53.2)),
    (-3.825, 0.33, (1.66, 20.4)),
    (-16.71, 0.616, None),
    (5.851, 0.67, (1.544, 56)),  # 10
    (-2.954, 0.35, None),
    (-10.255, 0.35, (1.544, 56)),
    (1.539, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.376, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.27658, -1.2352e-02, 3.5286e-02, -7.2742e-02, 6.8468e-02, -2.6532e-02, 0.0, 0.0),
    3: (-89.884, -6.1851e-02, 8.9553e-02, -3.8325e-02, -2.422e-02, 1.7584e-02, 0.0, 0.0),
    4: (-61.014, -1.0221e-01, 1.7541e-01, -1.6932e-01, 1.2574e-01, -7.9052e-02, 3.1403e-02, 0.0),
    5: (-1.0, -5.8484e-02, 9.5973e-02, -1.3966e-01, 1.5509e-01, -1.1607e-01, 3.9925e-02, 0.0),
    6: (-86.758, -6.7658e-02, -7.2631e-02, 5.3803e-02, -3.0774e-02, -4.9395e-02, 4.2008e-02, 0.0),
    7: (-8.8179, 4.5789e-01, -2.7697e-01, -2.6892e+00, 7.0061e+00, -8.1782e+00, 4.6002e+00, -9.7228e-01),
    8: (-88.038, -1.7681e-01, 4.891e-01, -1.9527e+00, 3.8324e+00, -4.0636e+00, 2.2516e+00, -5.1442e-01),
    9: (-8.8196, -1.5099e-01, 1.6741e-01, -2.3455e-01, 2.4633e-01, -1.5182e-01, 5.0316e-02, -6.8077e-03),
    10: (-52.882, 2.8535e-02, -3.868e-02, 2.0781e-02, -1.5726e-02, 5.53e-03, -8.0039e-04, 4.0215e-05),
    11: (-34.997, 8.039e-03, 4.3712e-02, -4.0323e-02, 1.3398e-02, -2.1357e-03, 1.6372e-04, -4.8514e-06),
    12: (-5.3063, -1.6384e-01, 9.1572e-02, -2.8082e-02, 5.651e-03, -7.1927e-04, 5.1671e-05, -1.5831e-06),
    13: (-8.6899, -9.5308e-02, 4.5506e-02, -1.5936e-02, 3.6268e-03, -4.9849e-04, 3.695e-05, -1.1186e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 5: 8, 6: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10191252B2/embodiment-4")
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
