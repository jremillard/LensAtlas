"""US9964737B2/embodiment-5: miniature camera lens, 6 elements, 4.718 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.718 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (6.517943431, 0.808, (1.544, 55.96)),
    (-18.07322281, 0.0, None),
    (INF, 0.223, None),
    (5.973853205, 0.35, (1.642, 22.46)),  # 5
    (2.892257501, 0.236, None),
    (3.284674656, 0.9, (1.544, 55.96)),
    (15.42528289, 0.634, None),
    (-2.057423518, 0.9, (1.544, 55.96)),
    (-1.201138101, 0.05, None),  # 10
    (3.013859874, 0.375, (1.642, 22.46)),
    (4.493353752, 0.178, None),
    (9.082918701, 0.453, (1.642, 22.46)),
    (1.683192517, 0.678, None),
    (INF, 0.42, (1.517, 64.13)),  # 15
    (INF, 1.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.3474756, -2.724251e-02, 1.805377e-01, -8.204402e-01, 1.859045e+00, -2.38764e+00, 1.753068e+00, -6.864993e-01, 1.112092e-01),
    3: (-89.99993, -4.215135e-02, 1.50311e-02, -4.223478e-02, 3.931983e-02, -1.881701e-02, 4.259879e-03, -3.32184e-04, 0.0),
    5: (3.777386, -7.005564e-02, 4.538811e-02, -7.54972e-02, 6.675384e-02, -3.544233e-02, 1.033496e-02, -1.249332e-03, 0.0),
    6: (-19.80901, 9.229578e-05, -3.568418e-03, -1.497487e-02, 1.546547e-02, -8.35153e-03, 2.312216e-03, -2.466164e-04, 0.0),
    7: (-26.19781, 1.618652e-02, -2.284271e-02, 7.14297e-03, 9.495566e-04, -2.369685e-03, 8.331559e-04, -8.753097e-05, 0.0),
    8: (-68.50519, -1.875489e-02, 5.522315e-03, -2.368744e-03, -6.948804e-04, 6.699414e-04, -2.078561e-04, 2.290213e-05, 0.0),
    9: (-0.7953836, 1.030411e-02, -5.494204e-03, 5.609844e-03, -2.773061e-04, -1.06167e-03, 3.54991e-04, -3.321804e-05, 0.0),
    10: (-2.668391, -6.444589e-02, 2.990923e-02, -1.712782e-02, 9.263761e-03, -3.147265e-03, 5.656657e-04, -3.961599e-05, 0.0),
    11: (-0.037165, -8.158345e-03, -4.888527e-02, 2.843227e-02, -7.631671e-03, 1.027716e-03, -6.919892e-05, 1.981548e-06, 0.0),
    12: (-13.8057, 1.501687e-01, -1.750827e-01, 8.067986e-02, -1.970862e-02, 2.683876e-03, -1.935124e-04, 5.78285e-06, 0.0),
    13: (-89.99813, 1.736128e-01, -1.469938e-01, 5.399969e-02, -1.073442e-02, 1.206056e-03, -7.232048e-05, 1.801333e-06, 0.0),
    14: (-4.79315, 1.45438e-02, -1.773318e-02, 5.507679e-03, -8.857225e-04, 7.984763e-05, -3.84076e-06, 7.670776e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9964737B2/embodiment-5")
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
