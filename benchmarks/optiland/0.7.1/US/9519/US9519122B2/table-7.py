"""US9519122B2/table-7: miniature camera lens, 6 elements, 3.88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.377, 0.442, (1.514, 56.8)),
    (11.905, 0.075, None),
    (5.71, 0.263, (1.65, 21.4)),
    (2.698, 0.413, None),  # 5
    (-4.303, 0.25, (1.634, 23.8)),
    (-13.524, 0.175, None),
    (-7.201, 0.558, (1.544, 55.9)),
    (-2.001, 0.187, None),
    (-1.67, 0.459, (1.544, 55.9)),  # 10
    (-1.058, 0.325, None),
    (10.526, 0.426, (1.544, 55.9)),
    (1.159, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.483, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.949, 2.5575e-01, -1.7605e-01, 2.5716e-01, -2.1051e-01, 4.7216e-02, -2.8577e-02),
    3: (-1.0, -1.2288e-02, 2.749e-02, -1.0025e-01, 1.6833e-01, -5.6296e-01, 3.2059e-01),
    4: (-50.0, -1.7963e-02, -2.0445e-02, 2.7939e-01, -1.1002e+00, 1.4161e+00, -6.9901e-01),
    5: (-1.0, -3.1483e-02, 4.7505e-02, 3.3134e-02, -3.5283e-01, 4.546e-01, -1.1413e-01),
    6: (-1.0, -2.4469e-01, -1.4571e-01, 3.6348e-01, -6.9583e-01, 3.5097e-01, 0.0),
    7: (-50.0, -1.5906e-01, -4.4919e-02, 1.0368e-01, -6.7559e-02, 6.7909e-02, 0.0),
    8: (14.6, -6.041e-03, 3.1349e-02, -2.0243e-01, 3.0532e-01, -1.7715e-01, 3.6151e-02),
    9: (-0.16556, -1.7114e-02, 1.1513e-02, 6.0694e-03, 2.2606e-04, 0.0, 0.0),
    10: (0.17807, 4.0551e-02, 1.2206e-02, 3.6176e-03, 3.1169e-03, 0.0, 0.0),
    11: (-4.2318, -1.0759e-01, 1.4816e-01, -1.3801e-01, 6.928e-02, -1.4503e-02, 8.3865e-04),
    12: (-1.0, -6.8561e-02, -2.1641e-02, 1.2518e-02, -9.6811e-04, -1.5681e-04, 1.7775e-05),
    13: (-5.1201, -7.4185e-02, 2.1657e-02, -7.1981e-03, 1.6416e-03, -2.1574e-04, 1.2563e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9519122B2/table-7")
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
