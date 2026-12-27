"""US9201217B2/embodiment-4: miniature camera lens, 5 elements, 3.88 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.4992, 0.69, (1.535, 55.7)),
    (91.1, 0.075, None),
    (123.851, 0.28, (1.633, 23.6)),
    (2.8493, 0.32, None),  # 5
    (11.8807, 0.66, (1.546, 55.9)),
    (69.2, 0.29, None),
    (-4.193, 0.63, (1.535, 55.7)),
    (-1.0169, 0.57, None),
    (-0.7972, 0.41, (1.535, 55.7)),  # 10
    (-3.7093, 0.03, None),
    (INF, 0.21, (1.517, 64)),
    (INF, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.3066, 1.0298e-02, 2.7183e-02, -7.368e-02, 1.1444e-01, -8.5728e-02, 1.1503e-03, 0.0, 0.0),
    3: (90.0, -1.342e-01, 3.3719e-01, -5.189e-01, 4.2809e-01, -5.019e-01, 3.0339e-01, 0.0, 0.0),
    4: (90.0, -1.9968e-01, 5.7905e-01, -6.8988e-01, 2.1672e-01, -9.3103e-02, 1.6031e-01, 0.0, 0.0),
    5: (-33.1344, 4.9917e-02, 2.2606e-01, -3.0544e-01, 3.9363e-01, -4.9766e-01, 3.1962e-01, 0.0, 0.0),
    6: (74.8523, -1.9561e-01, -1.6595e-02, 4.7649e-01, -1.5966e+00, 2.1784e+00, -1.2415e+00, 0.0, 0.0),
    7: (48.8605, -2.3586e-01, 8.051e-02, -1.0498e-01, -6.7808e-02, 1.0642e-01, -3.9756e-02, 0.0, 0.0),
    8: (1.7617, -2.7921e-01, -5.6977e-03, 1.5998e-01, -2.6109e-01, -1.3474e-01, 3.8008e-01, -1.422248e-01, 0.0),
    9: (-0.7724, 1.2392e-02, 4.7964e-02, -6.9595e-02, 2.997e-02, 4.7587e-03, -1.3518e-05, -1.45846e-03, 0.0),
    10: (-2.9078, 1.8158e-01, -8.7894e-02, -9.6652e-02, 9.6997e-02, -4.9322e-03, -2.7864e-02, 1.2519e-02, -1.6823e-03),
    11: (-78.7189, 1.7306e-01, -1.4989e-01, 5.4948e-02, -9.1447e-03, 9.0552e-06, 1.7057e-04, -1.0577e-05, -5.88e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201217B2/embodiment-4")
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
