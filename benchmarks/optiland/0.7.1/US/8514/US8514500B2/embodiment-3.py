"""US8514500B2/embodiment-3: miniature camera lens, 5 elements, 4.24 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.148, None),  # 1: stop
    (1.51382, 0.614, (1.535, 56.3)),
    (-16.5859, 0.05, None),
    (10.183, 0.25, (1.634, 23.8)),
    (2.67497, 0.83, None),  # 5
    (-0.69064, 0.25, (1.634, 23.8)),
    (-0.97277, 0.05, None),
    (1.34753, 0.686, (1.544, 55.9)),
    (1.58746, 0.25, None),
    (25.8204, 0.737, (1.535, 56.3)),  # 10
    (-16.3399, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.473, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.15862, 9.86562e-03, -1.94911e-02, -5.22519e-02, -1.17855e-01, 1.61659e-01, -1.4792e-01, -4.70789e-02),
    3: (2.88672, -1.23067e-01, -4.19284e-02, -2.19186e-02, -3.07602e-02, 8.40776e-03, 6.45731e-02, -7.40079e-02),
    4: (2.95785, 2.95612e-03, 1.26343e-02, -1.26335e-02, -7.0517e-02, 2.85176e-01, -1.16422e-01, -2.18195e-02),
    5: (-0.844812, 1.31051e-01, 1.54739e-02, 9.02303e-02, -1.1569e-01, -1.72842e-02, 2.74901e-01, -9.75137e-02),
    6: (-4.54291, -4.38869e-01, 3.27439e-01, 8.54154e-02, -8.43531e-02, -3.83334e-01, 6.97881e-01, -4.22205e-01),
    7: (-1.2887, -5.62199e-02, -3.73914e-03, 7.74361e-02, 6.25459e-02, -3.92733e-02, -4.2671e-02, 2.06193e-02),
    8: (-16.3212, -1.32922e-01, 4.64039e-02, -1.16172e-02, -1.50765e-03, -4.32811e-04, 4.90455e-04, 0.0),
    9: (-7.01849, -7.61412e-02, 2.16208e-02, -6.42259e-03, 7.5896e-04, -2.88259e-06, 0.0, 0.0),
    10: (-1.0, -1.75998e-02, 3.22757e-03, 3.05365e-04, -3.73619e-05, -1.15524e-05, 0.0, 0.0),
    11: (-1.0, -2.98901e-02, 4.91235e-03, 2.86462e-04, -4.06641e-05, -9.17646e-06, -6.24804e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-3")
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
