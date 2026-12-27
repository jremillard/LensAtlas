"""US8345358B2/embodiment-7: miniature camera lens, 5 elements, 4.94 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.94 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.9891, 0.5, (1.544, 55.9)),  # 1
    (1.40223, 1.494, None),
    (5.616, 2.23, (1.634, 23.8)),
    (24.0792, 0.035, None),
    (INF, -0.005, None),  # 5: stop
    (6.5303, 3.0, (1.535, 56.3)),
    (-2.99853, -0.245, None),
    (INF, 0.397, None),
    (-3.8158, 0.3, (1.634, 23.8)),
    (6.5796, 0.882, None),  # 10
    (5.0106, 3.0, (1.544, 55.9)),
    (-4.9001, 4.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 2.849, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.81699, -8.38848e-03, 6.50289e-04, -1.95971e-05, 0.0, 0.0),
    2: (-0.799108, -3.98687e-03, -6.98718e-04, -1.01062e-04, 5.42089e-05, -1.88383e-07),
    3: (4.02921, 2.11172e-03, -6.40156e-04, 1.54584e-04, -1.62189e-05, -2.37402e-13),
    4: (42.2417, -1.57199e-02, 8.5015e-03, -2.17998e-04, -4.37722e-04, -2.49024e-13),
    6: (-79.4408, 9.74631e-03, -5.18712e-03, 4.7637e-03, -1.31052e-03, 0.0),
    7: (-7.25028, 3.54863e-03, -1.07124e-02, 1.42456e-03, -6.58582e-05, -1.1531e-06),
    9: (-11.385, 7.77099e-03, -1.35244e-02, 1.92033e-03, -1.67746e-04, -8.528e-13),
    10: (-46.701, 1.04391e-02, -6.40507e-03, 1.61191e-03, -2.25502e-04, 1.32289e-05),
    11: (-11.7351, 2.57142e-03, -5.98586e-05, 1.3589e-05, -4.31544e-07, 0.0),
    12: (-3.13327, -1.03347e-03, 1.64829e-04, 2.14296e-07, 9.49148e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8345358B2/embodiment-7")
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
