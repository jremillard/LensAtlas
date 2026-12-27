"""US8422146B1/embodiment-9: miniature camera lens, 4 elements, 3 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.71421, 0.447, (1.534, 55.1)),  # 1
    (23.5901, 0.113, None),
    (INF, 0.361, None),  # 3: stop
    (-7.9816, 0.22, (1.632, 23.4)),
    (89.2857, 0.222, None),  # 5
    (-2.10182, 0.886, (1.53, 55.8)),
    (-0.61843, 0.07, None),
    (-56.3507, 0.495, (1.53, 55.8)),
    (0.80235, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.573, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-16.75, 4.06679e-01, -9.39691e-01, 1.95701e+00, -2.86559e+00, 2.16301e+00, -6.95309e-01),
    2: (0.000000000000401457, -5.41579e-02, 2.08955e-01, -1.36626e+00, 3.57261e+00, -5.51157e+00, 3.83006e+00),
    4: (-11.2585, -9.6014e-02, 7.88299e-01, -9.93631e+00, 4.28131e+01, -8.90764e+01, 7.19229e+01),
    5: (-18.325, 1.18699e-01, -5.17565e-01, 2.29866e+00, -7.96612e+00, 1.32579e+01, -8.5139e+00),
    6: (4.7599, 1.07454e-01, 3.10808e-01, -1.28794e+00, 5.23062e+00, -8.04803e+00, 4.50703e+00),
    7: (-3.85125, -5.63938e-01, 1.05803e+00, -1.49946e+00, 1.25505e+00, -3.0998e-01, -4.83333e-02),
    8: (-17.732, -1.24265e-01, 3.85548e-02, 3.49505e-02, -2.49312e-02, 6.00269e-03, -5.64428e-04),
    9: (-7.1963, -1.41191e-01, 8.05677e-02, -3.52851e-02, 9.05579e-03, -1.12009e-03, 3.64813e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8422146B1/embodiment-9")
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
