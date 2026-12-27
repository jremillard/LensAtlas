"""US11106011B2/embodiment-1: miniature camera lens, 7 elements, 5.88 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.88 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.116, 1.258, (1.545, 56)),  # 1
    (-6.411, 0.04, None),
    (-3.297, 0.2, (1.669, 19.4)),
    (-7.68, 0.055, None),
    (3.223, 0.226, (1.563, 42.5)),  # 5
    (2.067, 0.266, None),
    (INF, 0.144, None),  # 7: stop
    (5.33, 0.38, (1.669, 19.4)),
    (9.799, 0.956, None),
    (-33.915, 0.22, (1.669, 19.4)),  # 10
    (8.808, 0.087, None),
    (-16.181, 0.582, (1.534, 55.9)),
    (9.24, 0.05, None),
    (4.818, 0.597, (1.68, 18.4)),
    (5.76, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.731, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3322, 1.1587e-02, -1.7108e-04, 7.9764e-04, -2.2264e-04, -2.6605e-05, 0.0, 0.0),
    2: (8.2505, 8.374e-02, -5.28e-02, 1.9688e-02, -3.77e-03, 2.884e-04, 0.0, 0.0),
    3: (-25.475, 2.3322e-01, -2.0542e-01, 9.617e-02, -2.2292e-02, 2.0824e-03, 0.0, 0.0),
    4: (7.9316, 3.6417e-01, -2.3011e-01, 2.6016e-02, 4.156e-02, -1.2528e-02, 0.0, 0.0),
    5: (-90.0, 1.6697e-01, -4.932e-02, -8.5532e-02, 7.537e-02, -1.4796e-02, -9.6149e-04, 0.0),
    6: (-22.635, 6.8438e-02, 1.1605e-03, -5.854e-02, 4.0508e-02, -8.1995e-03, 0.0, 0.0),
    8: (7.9166, 5.4059e-03, -2.5898e-03, -2.5532e-03, -1.744e-03, 4.9946e-04, 0.0, 0.0),
    9: (3.2612, -2.5884e-03, -6.4784e-03, -6.4586e-03, -6.6881e-04, 2.1534e-04, 0.0, 0.0),
    10: (85.259, -1.7281e-01, 7.4063e-02, -1.4907e-01, 1.3774e-01, -1.0192e-01, 1.702e-02, 9.2052e-03),
    11: (-2.926, -2.6921e-01, 2.6152e-01, -2.7417e-01, 2.3304e-01, -1.4168e-01, 4.9339e-02, -6.7712e-03),
    12: (76.74, -1.653e-01, 1.4175e-01, -6.4203e-02, 2.4311e-02, -1.1257e-02, 2.4175e-03, 0.0),
    13: (-90.0, -6.2189e-02, 2.7638e-02, -1.4924e-02, 3.6771e-03, -1.3696e-04, -6.9779e-05, 0.0),
    14: (-40.431, -8.7083e-02, 2.0867e-02, 8.9309e-03, -9.8857e-03, 3.8647e-03, -7.1648e-04, 5.0679e-05),
    15: (4.9279, -9.7139e-02, 3.0236e-02, -9.0891e-03, 2.6891e-03, -6.3853e-04, 9.1143e-05, -5.8225e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106011B2/embodiment-1")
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
