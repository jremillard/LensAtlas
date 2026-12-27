"""US10054767B2/embodiment-4: miniature camera lens, 6 elements, 3.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.94 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (5.268187817, 0.694, (1.544, 55.96)),
    (-31.98141678, 0.0, None),
    (INF, 0.177, None),
    (4.600818207, 0.325, (1.642, 22.46)),  # 5
    (2.873320313, 0.247, None),
    (7.545434815, 0.842, (1.544, 55.96)),
    (-17.78998541, 0.352, None),
    (-2.345566694, 0.846, (1.544, 55.96)),
    (-1.065308966, 0.05, None),  # 10
    (11.85883661, 0.375, (1.642, 22.46)),
    (-3.375695316, 0.05, None),
    (9.192718927, 0.4, (1.642, 22.46)),
    (1.003757009, 0.767, None),
    (INF, 0.42, (1.517, 64.13)),  # 15
    (INF, 0.93, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-29.76912, 2.571998e-02, 1.860553e-02, -3.488367e-01, 1.069098e+00, -1.652708e+00, 1.397485e+00, -6.173167e-01, 1.112092e-01),
    3: (-90.0, -6.591886e-02, 9.145645e-02, -2.178678e-01, 2.637743e-01, -1.861199e-01, 6.895518e-02, -1.062283e-02, 0.0),
    5: (-56.32599, -3.974732e-02, 3.854546e-03, -6.140982e-02, 4.087389e-02, 6.436621e-03, -2.144297e-02, 6.495295e-03, 0.0),
    6: (-6.77533, -5.805278e-02, 6.393928e-02, -1.02265e-01, 8.780849e-02, -4.48761e-02, 1.185438e-02, -1.209823e-03, 0.0),
    7: (-13.55488, -3.886677e-02, -1.268655e-02, 4.112553e-02, -5.496756e-02, 3.038767e-02, -7.249228e-03, 6.292737e-04, 0.0),
    8: (-68.47853, -4.826957e-02, -2.043528e-03, -7.532372e-03, 1.771374e-03, 1.376129e-03, -4.141862e-04, 2.152106e-05, 0.0),
    9: (-1.4525, -3.964479e-02, 4.292578e-02, -8.949003e-02, 8.271459e-02, -3.333039e-02, 6.210657e-03, -4.42337e-04, 0.0),
    10: (-1.715384, -1.008729e-02, 3.436981e-02, -6.725802e-02, 5.078297e-02, -1.725228e-02, 2.725816e-03, -1.625048e-04, 0.0),
    11: (-10.96525, -1.508345e-01, 1.691599e-01, -7.936728e-02, 2.003074e-02, -3.01115e-03, 2.539701e-04, -9.623503e-06, 0.0),
    12: (-73.87733, -6.20587e-02, 1.211279e-01, -6.06859e-02, 1.491912e-02, -2.021807e-03, 1.451725e-04, -4.324871e-06, 0.0),
    13: (-87.27492, 1.073801e-01, -6.600122e-02, 1.917932e-02, -3.139029e-03, 2.955909e-04, -1.488823e-05, 3.076089e-07, 0.0),
    14: (-4.325706, -1.726324e-03, -7.518685e-03, 2.10132e-03, -2.682324e-04, 1.65081e-05, -3.391227e-07, -4.747157e-09, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10054767B2/embodiment-4")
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
