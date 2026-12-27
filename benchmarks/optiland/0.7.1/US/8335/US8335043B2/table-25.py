"""US8335043B2/table-25: miniature camera lens, 6 elements, 6.48 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.48 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.372896, 1.45, (1.53, 55.8)),  # 1
    (1.863485, 1.035, None),
    (36.566128, 0.646, (1.614, 25.6)),
    (13.28184, 0.199, None),
    (4.949803, 0.797, (1.543, 56.5)),  # 5
    (-11.680493, 0.04, None),
    (INF, 0.23, None),  # 7: stop
    (7.419913, 1.449, (1.517, 64.2)),
    (-1.780861, 0.083, None),
    (-2.94629, 0.45, (1.583, 30.2)),  # 10
    (5.369251, 0.943, None),
    (3.474534, 0.677, (1.65, 21.4)),
    (2.62148, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.16031, 2.0422e-02, -8.10236e-03, 9.73522e-04, -4.40335e-05),
    2: (-1.87392, -2.54079e-04, -5.23912e-03, 6.79689e-03, -1.50181e-03),
    3: (73.2838, 4.30155e-02, 3.63783e-03, -1.15248e-03, -1.477e-03),
    4: (89.9991, 4.46201e-02, 1.09999e-02, 1.37326e-04, -6.55166e-03),
    5: (4.3071, 9.22747e-03, 3.55915e-02, -7.16999e-05, 3.12464e-03),
    6: (64.1233, 7.14949e-03, 6.68309e-02, -5.42278e-02, 5.22801e-02),
    10: (0.676343, -1.04681e-01, 1.74568e-02, 1.40302e-02, -3.37468e-03),
    11: (-70.7575, -6.02578e-02, 8.26398e-03, 4.6646e-04, 8.44401e-05),
    12: (-88.7968, -1.86598e-03, 3.99402e-03, -2.11209e-03, 4.14398e-05),
    13: (-71.2362, -5.279e-02, 2.27806e-02, -5.19839e-03, 3.99057e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8335043B2/table-25")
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
