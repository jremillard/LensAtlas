"""US8804253B2/embodiment-4: miniature camera lens, 5 elements, 4.07 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.07 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.134, None),  # 1: stop
    (1.71376, 0.546, (1.544, 55.9)),
    (-24.5474, 0.1, None),
    (-3.2464, 0.255, (1.634, 23.8)),
    (-15.8048, 0.124, None),  # 5
    (3.0032, 0.334, (1.634, 23.8)),
    (2.53954, 0.619, None),
    (15.674, 0.577, (1.544, 55.9)),
    (-3.7654, 0.454, None),
    (4.5705, 0.691, (1.544, 55.9)),  # 10
    (1.47804, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.548198, -7.26917e-03, -2.01383e-02, -4.98978e-02, 5.18816e-02, -8.0986e-02, 0.0),
    3: (-1.0, -4.88649e-02, -5.29343e-02, -5.97358e-02, 1.12644e-01, -8.97977e-02, 0.0),
    4: (-5.86979, 1.80277e-01, -1.91219e-01, 1.77025e-01, -9.84851e-02, 2.30669e-02, 0.0),
    5: (-1.0, 1.43262e-01, -9.74449e-03, -1.93519e-02, -5.18966e-03, -3.22061e-02, 0.0),
    6: (-1.62681, -2.33951e-01, 1.90369e-01, -1.99128e-01, 1.37148e-01, -5.29703e-02, 0.0),
    7: (-8.20615, -1.16002e-01, 4.52361e-02, 2.67286e-02, -5.31356e-02, 2.78312e-02, 9.75389e-03),
    8: (-1.0, 2.09601e-03, -2.14914e-03, -8.05227e-02, 1.0812e-01, -6.25864e-02, 1.32587e-02),
    9: (-0.884594, -2.83974e-02, -4.42188e-03, 1.59642e-03, 6.86182e-03, -2.88267e-03, 3.46527e-04),
    10: (-1.0, -2.50198e-01, 2.3028e-02, 2.24579e-02, -5.43873e-03, 2.21535e-04, 1.25201e-05),
    11: (-3.44593, -1.52587e-01, 6.78515e-02, -2.36587e-02, 5.19056e-03, -6.32614e-04, 3.19528e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8804253B2/embodiment-4")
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
