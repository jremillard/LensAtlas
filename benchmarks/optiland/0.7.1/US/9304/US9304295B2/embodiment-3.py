"""US9304295B2/embodiment-3: miniature camera lens, 6 elements, 3.56 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.56 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.868, 0.33, (1.5, 66)),  # 1
    (3.132, 0.081, None),
    (INF, 0.014, None),  # 3: stop
    (1.602, 0.464, (1.535, 56.3)),
    (3.74, 0.28, None),  # 5
    (289.335, 0.44, (1.544, 55.9)),
    (-3.228, 0.068, None),
    (-1.632, 0.6, (1.535, 55.7)),
    (-1.803, 0.05, None),
    (387.53, 0.509, (1.634, 23.8)),  # 10
    (6.135, 0.061, None),
    (1.52, 0.873, (1.535, 55.7)),
    (1.348, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.75, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.1881, -5.4914e-02, 2.0352e-01, -3.4708e-01, 3.4051e-01, -1.5507e-01, 0.0, 0.0),
    2: (-9.6326, -4.9752e-01, 1.2283e+00, -2.1218e+00, 2.148e+00, -1.0017e+00, 0.0, 0.0),
    4: (-0.51691, -5.3087e-01, 8.8526e-01, -1.6405e+00, 1.8411e+00, -1.0962e+00, 1.9196e-02, 0.0),
    5: (-9.1189, -1.5561e-01, -1.5533e-01, 3.6493e-01, -6.476e-01, 6.3842e-01, -2.6925e-01, 0.0),
    6: (3.0, -1.3425e-01, -1.0507e-01, 6.5483e-03, 7.5723e-02, -8.2042e-02, 7.1683e-02, 0.0),
    7: (-1.8642, -1.7795e-01, -3.7754e-02, 1.9918e-01, -1.4579e-01, -2.4732e-02, 5.5197e-02, 0.0),
    8: (-1.1498, -1.2013e-01, 7.3517e-02, 4.1595e-01, -8.0463e-01, 6.1833e-01, -1.6628e-01, 0.0),
    9: (-0.58623, -2.0658e-01, 2.8992e-01, -2.4133e-01, 1.114e-01, -3.2045e-02, 1.0243e-02, 0.0),
    10: (-10.0, 9.6735e-03, -1.4732e-01, 9.7435e-02, -4.6946e-02, -8.8781e-04, 5.9432e-03, 0.0),
    11: (-10.0, 1.1619e-01, -3.0218e-01, 2.9549e-01, -1.7356e-01, 6.1076e-02, -1.1356e-02, 8.3927e-04),
    12: (-3.6876, -1.5807e-01, 1.8629e-02, 2.0659e-02, -9.7136e-03, 2.1777e-03, -2.681e-04, 1.0394e-05),
    13: (-1.5188, -2.0193e-01, 1.0433e-01, -4.3773e-02, 1.2984e-02, -2.4224e-03, 2.5213e-04, -1.1255e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9304295B2/embodiment-3")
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
