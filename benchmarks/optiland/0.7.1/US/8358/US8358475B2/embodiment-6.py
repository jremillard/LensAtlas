"""US8358475B2/embodiment-6: miniature camera lens, 4 elements, 2.4 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.4 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.88748, 0.492, (1.544, 55.9)),
    (-6.9201, 0.441, None),
    (-1.02452, 0.272, (1.65, 21.4)),
    (-1.00268, 0.08, None),  # 5
    (-0.74093, 0.597, (1.53, 55.8)),
    (-0.89092, 0.05, None),
    (0.91919, 0.417, (1.53, 55.8)),
    (0.8373, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.449, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.00284, -6.8299e-02, -2.41468e-01, 3.43952e-01, -4.17435e-01, -2.1066e+00, -2.05374e-01),
    3: (0.0, -1.97382e-01, -2.12478e-01, 8.1947e-02, -2.17479e+00, 4.90123e+00, -5.1593e+00),
    4: (-10.0, -7.97702e-01, -4.03319e-01, 7.38922e-01, -1.09865e-01, 0.0, 0.0),
    5: (-20.0, 3.55131e-01, -1.09292e+00, 7.01821e-01, -1.47252e-01, 2.99785e-02, 0.0),
    6: (-11.2171, 5.30579e-01, -9.43253e-01, 4.45987e-01, -5.45256e-02, 4.81656e-02, 0.0),
    7: (-0.502407, -1.60754e-02, 1.67839e-01, -1.01533e-01, 1.28445e-01, 8.49875e-03, -1.26399e-02),
    8: (-3.96283, -1.1047e-01, -3.58971e-02, 1.12088e-01, -8.58469e-02, 3.18825e-02, -5.0732e-03),
    9: (-1.80033, -3.54879e-01, 2.35907e-01, -1.13045e-01, 3.24706e-02, -4.31034e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358475B2/embodiment-6")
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
