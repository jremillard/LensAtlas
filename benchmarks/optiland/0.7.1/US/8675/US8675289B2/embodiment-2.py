"""US8675289B2/embodiment-2: miniature camera lens, 5 elements, 2.93 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.93 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.119, None),  # 1: stop
    (1.45411, 0.416, (1.544, 55.9)),
    (14.9042, 0.166, None),
    (-68.9655, 0.26, (1.634, 23.8)),
    (2.14146, 0.106, None),  # 5
    (9.2444, 0.475, (1.544, 55.9)),
    (-1.35702, 0.343, None),
    (-0.63001, 0.28, (1.544, 55.9)),
    (-0.69947, 0.173, None),
    (2.15512, 0.58, (1.535, 56.3)),  # 10
    (0.92794, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.119189, 2.838e-03, 5.88342e-02, -2.70836e-01, 6.94897e-01, -1.68947e+00, 8.21146e-02, 0.0),
    3: (-1.0, -1.3663e-01, -4.28918e-02, -1.20364e-01, -7.60301e-01, -1.06898e+00, -1.29541e-01, 0.0),
    4: (-1.0, -5.71493e-01, 6.66416e-01, -1.63486e+00, 5.35974e-01, -1.21658e+00, 7.48578e-02, 0.0),
    5: (-26.2139, -2.44833e-01, 3.84414e-01, -5.83511e-01, 3.01572e-03, -5.19946e-04, 5.49395e-02, 0.0),
    6: (3.0, -2.3653e-01, 8.1581e-02, 6.25944e-01, -4.22372e-01, -1.68576e+00, 2.97235e+00, -1.60448e+00),
    7: (0.939146, 1.70485e-02, -3.59319e-02, 1.11889e-01, 6.88362e-01, -4.63342e-01, 7.36339e-02, 0.0),
    8: (-2.19612, 8.75181e-02, -7.21832e-01, 1.45522e+00, -1.1634e+00, 8.50274e-02, 4.3141e-01, -3.23651e-01),
    9: (-0.75558, 4.89289e-01, -3.66471e-01, 1.23096e-01, 2.23102e-01, -1.08355e-01, -1.46008e-01, 1.09012e-01),
    10: (-30.0, -2.47389e-01, 6.51623e-02, -4.38007e-02, 1.20796e-02, 2.56258e-03, -1.23052e-03, 8.02072e-04),
    11: (-6.82458, -1.20002e-01, 5.0155e-02, -2.24373e-02, 5.66814e-03, -8.55173e-04, 7.07758e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8675289B2/embodiment-2")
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
