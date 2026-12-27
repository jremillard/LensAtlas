"""US9256054B2/embodiment-4: miniature camera lens, 6 elements, 2.84 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.84 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.654, 0.381, (1.583, 46.5)),  # 1
    (2.198, 0.04, None),
    (1.888, 0.282, (1.544, 55.9)),
    (8.589, 0.03, None),
    (INF, 0.02, None),  # 5: stop
    (2.042, 0.24, (1.639, 23.5)),
    (1.401, 0.173, None),
    (5.553, 0.318, (1.53, 55.8)),
    (-7.593, 0.315, None),
    (-2.482, 0.277, (1.64, 23.3)),  # 10
    (-3.361, 0.043, None),
    (1.257, 0.558, (1.535, 55.7)),
    (0.982, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.378, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.7671, -1.0863e-01, 7.1389e-02, -4.5083e-01, 8.4732e-01, -6.673e-01, 2.1872e-01, 0.0),
    2: (-0.034884, -3.0626e-01, -3.8619e-01, 1.239e+00, 1.4261e-01, -2.7194e+00, 2.2618e+00, 0.0),
    3: (1.8009, -6.2163e-02, -3.9555e-01, 5.3105e-01, 1.4103e+00, -4.4166e+00, 3.5302e+00, 0.0),
    4: (18.641, 7.3608e-02, 2.2477e-01, -3.1762e+00, 4.6345e+00, 5.6979e-01, -2.7617e+00, 0.0),
    6: (1.5938, -3.5478e-01, 3.0828e-01, -1.1746e+00, -2.877e+00, 1.5133e+01, -1.2691e+01, 0.0),
    7: (-7.2521, -1.6692e-02, 2.6537e-01, -2.7155e+00, 9.8436e+00, -1.7872e+01, 1.3814e+01, 0.0),
    8: (20.0, -2.9632e-02, -2.4835e-01, 1.6753e+00, -3.9565e+00, 1.9749e-01, 1.1016e+01, -1.2478e+01),
    9: (-20.584, 4.9999e-02, -7.2635e-01, 2.5382e+00, -4.9053e+00, 5.3042e+00, -2.377e+00, 0.0),
    10: (-35.86, 4.6362e-01, -2.3963e+00, 8.0263e+00, -2.2089e+01, 3.7846e+01, -3.5202e+01, 1.3174e+01),
    11: (-1.0, -2.9895e-01, 1.8167e+00, -5.5603e+00, 8.9876e+00, -8.1231e+00, 3.7777e+00, -6.9229e-01),
    12: (-21.408, -5.6157e-01, 3.3538e-01, -6.3962e-02, -1.8444e-03, 3.1349e-03, 5.4227e-05, -3.1823e-04),
    13: (-5.9762, -2.5048e-01, 1.4963e-01, -5.946e-02, 8.2091e-03, 5.6244e-04, -1.3049e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9256054B2/embodiment-4")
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
