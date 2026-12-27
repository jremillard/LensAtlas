"""US11106012B2/embodiment-1: wide-angle lens, 6 elements, 2.1 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.1 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.478, 0.717, (1.515, 56.6)),  # 1
    (-100.0, 0.36, None),
    (2.906, 0.343, (1.584, 28.2)),
    (2.29, 0.246, None),
    (INF, -0.033, None),  # 5: stop
    (3.094, 0.892, (1.544, 55.9)),
    (-1.126, -0.116, None),
    (INF, 0.205, None),
    (3.266, 0.264, (1.65, 21.4)),
    (1.662, 0.537, None),  # 10
    (-2.2, 0.806, (1.544, 55.9)),
    (-0.807, 0.101, None),
    (1.648, 0.34, (1.607, 26.6)),
    (0.639, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.329, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.5779, 1.6994e-01, -1.14e-01, 6.7831e-02, -2.7168e-02, 6.7097e-03, -8.6194e-04, 3.8658e-05),
    2: (-90.0, 2.8603e-01, -8.1153e-02, -2.5561e-01, 9.2406e-01, -1.056e+00, 4.9829e-01, 0.0),
    3: (1.5757, -8.5309e-03, -9.8556e-02, 3.3903e-01, -1.8968e-01, 0.0, 0.0, 0.0),
    4: (-13.883, 1.4528e-01, -2.6914e-02, 6.6672e-01, -5.4942e-01, 0.0, 0.0, 0.0),
    6: (15.684, -7.7827e-02, -2.4655e-01, 6.4331e-01, -2.3565e+00, 0.0, 0.0, 0.0),
    7: (0.075745, -1.483e-01, 5.943e-01, -1.5045e+00, 2.2914e+00, -3.6786e+00, 4.3926e+00, -2.7756e+00),
    9: (-3.8037, -4.7389e-01, 7.8552e-01, -1.8698e+00, 4.2329e+00, -8.1341e+00, 8.9452e+00, -4.3694e+00),
    10: (-1.6639, -2.8926e-01, 1.9595e-01, 1.9356e-01, -6.9351e-01, 7.7775e-01, -4.2275e-01, 9.3128e-02),
    11: (1.0668, 1.5807e-01, -1.1769e-01, -7.9647e-02, 2.0068e-01, -1.0098e-01, 1.4715e-02, 7.3752e-04),
    12: (-1.4161, 2.95e-01, -3.7411e-01, 2.5701e-01, -1.4091e-01, 7.0989e-02, -2.1063e-02, 2.432e-03),
    13: (-39.666, -1.442e-01, -1.9017e-02, -8.7993e-03, 3.0125e-02, -1.2957e-02, 2.2141e-03, -1.3885e-04),
    14: (-5.2577, -1.3898e-01, 6.7514e-02, -2.6823e-02, 7.2638e-03, -1.3014e-03, 1.3874e-04, -6.4712e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106012B2/embodiment-1")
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
