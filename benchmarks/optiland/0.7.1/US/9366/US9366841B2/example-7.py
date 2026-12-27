"""US9366841B2/example-7: miniature camera lens, 6 elements, 3.56 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.56 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.155, None),  # 1: stop
    (2.076, 0.544, (1.6097, 57.7)),
    (-15.344, 0.054, None),
    (2.269, 0.323, (1.6355, 24)),
    (1.18, 0.34, None),  # 5
    (3.444, 0.498, (1.535, 56.1)),
    (-109.703, 0.284, None),
    (-1.169, 0.32, (1.6355, 24)),
    (-1.888, 0.034, None),
    (1.917, 0.586, (1.535, 56.1)),  # 10
    (-1.425, 0.148, None),
    (-1.525, 0.368, (1.535, 56.1)),
    (2.025, 0.3, None),
    (INF, 0.145, (1.5168, 64.2)),
    (INF, 0.574, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.566e-02, 2.088e-02, -3.718e-01, 9.77e-01, -1.079e+00, 4.256e-01, 0.0),
    3: (0.0, -3.948e-02, 2.914e-01, -6.289e-01, 7.026e-01, -5.161e-01, 1.882e-01, 0.0),
    4: (-28.66, 4.139e-02, 2.968e-02, 6.667e-02, -4.295e-01, 6.176e-01, -4.948e-01, 2.024e-01),
    5: (-3.892, -4.57e-02, 1.407e-01, -8.084e-02, 1.056e-01, -1.748e-01, -1.205e-02, 1.09e-01),
    6: (0.0, -1.483e-01, -6.069e-03, -4.182e-02, 1.155e-01, 2.803e-02, -1.337e-02, -1.763e-02),
    7: (0.0, -8.94e-02, 1.846e-02, -2.639e-01, 1.313e-01, 1.293e-01, -2.445e-02, -2.722e-02),
    8: (0.0, 4.686e-01, -3.065e-01, 5.616e-02, 8.099e-02, 8.334e-03, -1.51e-02, 0.0),
    9: (-0.3524, -1.793e-02, 1.294e-01, -2.717e-02, -2.416e-02, 8.365e-03, 0.0, 0.0),
    10: (-15.08, -9.813e-02, 6.558e-02, -5.815e-02, -1.595e-03, 1.065e-02, -3.598e-03, 0.0),
    11: (-15.85, 1.326e-01, -6.64e-02, -4.585e-03, 4.563e-03, 6.051e-04, -3.576e-04, 0.0),
    12: (-17.56, -4.052e-03, 6.89e-03, 1.628e-04, -4.026e-04, -2.141e-05, 4.016e-05, -5.913e-06),
    13: (-16.96, -6.286e-02, 1.292e-02, -3.637e-03, 7.523e-05, 1.65e-04, 4.066e-06, -4.436e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366841B2/example-7")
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
