"""US10571661B2/embodiment-5: miniature camera lens, 8 elements, 4.56 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.56 / 1.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.387, None),  # 1: stop
    (2.264, 0.642, (1.535, 55.8)),
    (4.221, 0.048, None),
    (3.153, 0.202, (1.671, 19.5)),
    (2.345, 0.208, None),  # 5
    (2.44, 0.488, (1.544, 56)),
    (6.044, 0.073, None),
    (INF, 0.42, None),
    (528.763, 0.272, (1.671, 19.5)),
    (12.347, 0.172, None),  # 10
    (-5.075, 0.526, (1.544, 56)),
    (-1.891, 0.069, None),
    (5.629, 0.379, (1.671, 19.5)),
    (3.729, 0.634, None),
    (1.646, 0.378, (1.53, 55.8)),  # 15
    (1.105, 0.387, None),
    (-59.623, 0.442, (1.639, 23.3)),
    (-89.336, 0.299, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.113, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.17992, -2.3168e-03, 2.0819e-03, -8.8122e-03, 6.1312e-03, -3.0725e-03, 4.2969e-04, 0.0, 0.0, 0.0),
    3: (-0.87259, -2.9017e-02, -3.0175e-02, 2.2261e-02, -7.2593e-03, 6.4481e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-26.564, 1.1658e-02, -7.5949e-02, 8.7431e-02, -4.3674e-02, 1.2358e-02, -1.6039e-03, 0.0, 0.0, 0.0),
    5: (-12.345, 5.5408e-03, -3.877e-02, 5.0172e-02, -1.8363e-02, 8.6512e-04, 8.9868e-04, 0.0, 0.0, 0.0),
    6: (-9.2403, 3.1431e-02, -5.2698e-02, 2.6249e-02, -9.2839e-03, 3.8706e-04, 7.4904e-04, 0.0, 0.0, 0.0),
    7: (6.9357, -9.7482e-03, -1.9227e-02, -5.5651e-03, 5.9304e-03, -2.1474e-03, 1.7616e-04, 0.0, 0.0, 0.0),
    9: (-21.585, -1.2489e-01, 1.5744e-01, -3.1779e-01, 3.0813e-01, -1.4703e-01, 3.2643e-02, -2.5225e-03, 0.0, 0.0),
    10: (53.417, -1.9848e-01, 3.8749e-01, -5.8212e-01, 4.5895e-01, -1.9323e-01, 4.076e-02, -3.3385e-03, 2.7057e-07, 0.0),
    11: (9.3168, -1.6309e-01, 5.3201e-01, -6.7838e-01, 4.66e-01, -1.7727e-01, 3.3965e-02, -2.1823e-03, -9.0546e-05, 0.0),
    12: (-1.4348, 7.1684e-02, -8.781e-02, 8.0966e-02, -4.454e-02, 1.3155e-02, -1.8009e-03, 7.8936e-05, 0.0, 0.0),
    13: (1.5297, 1.3332e-01, -2.5453e-01, 2.1012e-01, -1.195e-01, 4.5363e-02, -1.1179e-02, 1.6143e-03, -1.0128e-04, 0.0),
    14: (-9.7262, 4.3111e-02, -8.0934e-02, 4.2532e-02, -1.4166e-02, 2.8939e-03, -3.1529e-04, 1.3849e-05, 0.0, 0.0),
    15: (-6.3267, -1.8181e-01, 9.4869e-02, -5.7436e-02, 2.6763e-02, -7.6649e-03, 1.3306e-03, -1.3776e-04, 7.8482e-06, -1.8964e-07),
    16: (-4.4864, -1.2114e-01, 5.7826e-02, -2.233e-02, 5.8772e-03, -9.4439e-04, 8.575e-05, -3.7276e-06, 2.6386e-08, 2.1119e-09),
    17: (90.0, -5.9752e-02, 6.7728e-02, -3.5115e-02, 1.0019e-02, -1.7284e-03, 1.8564e-04, -1.2162e-05, 4.4548e-07, -7.0015e-09),
    18: (-90.0, -2.7501e-02, 3.2251e-02, -1.4585e-02, 3.4594e-03, -4.9123e-04, 4.3627e-05, -2.3901e-06, 7.4254e-08, -1.0048e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-5")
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
