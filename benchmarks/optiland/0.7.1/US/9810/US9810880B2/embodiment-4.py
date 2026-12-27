"""US9810880B2/embodiment-4: miniature camera lens, 6 elements, 4.59 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.59 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.425, None),  # 1: stop
    (1.788, 0.741, (1.544, 55.9)),
    (9.086, 0.035, None),
    (INF, 0.021, None),
    (6.193, 0.23, (1.639, 23.5)),  # 5
    (2.642, 0.308, None),
    (4.69, 0.367, (1.544, 55.9)),
    (8.499, 0.282, None),
    (7.178, 0.33, (1.639, 23.5)),
    (6.008, 0.446, None),  # 10
    (-64.372, 0.701, (1.544, 55.9)),
    (-1.3, 0.29, None),
    (-2.509, 0.404, (1.544, 55.9)),
    (1.88, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.454, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.0269, 1.7161e-01, -1.4641e-01, 1.5051e-01, -1.211e-01, 6.0311e-02, -1.4267e-02, 0.0),
    3: (-74.61, -1.8972e-01, 4.5034e-01, -5.6805e-01, 3.7667e-01, -9.1365e-02, -2.9596e-02, 1.482e-02),
    5: (-13.731, -3.1522e-01, 7.9392e-01, -1.1064e+00, 9.3896e-01, -4.3708e-01, 8.3944e-02, 0.0),
    6: (-3.2266, -1.482e-01, 3.9252e-01, -4.669e-01, 3.1291e-01, -7.5864e-02, -2.9137e-03, 0.0),
    7: (-82.589, 1.658e-02, -9.5029e-02, 9.2375e-02, -3.3435e-02, -9.6619e-02, 1.344e-01, -4.4414e-02),
    8: (-10.021, -1.2462e-01, 2.4765e-01, -5.4489e-01, 6.9096e-01, -5.4564e-01, 2.4632e-01, -4.4914e-02),
    9: (-18.174, -1.3485e-01, -1.8037e-02, 1.9753e-01, -2.8588e-01, 1.7122e-01, -3.6861e-02, 0.0),
    10: (-5.673, -1.0099e-01, -8.1708e-02, 2.3602e-01, -2.6032e-01, 1.4955e-01, -4.2485e-02, 4.6744e-03),
    11: (-99.0, 2.401e-02, -5.8911e-02, 1.8865e-02, 1.0002e-03, -5.0579e-03, 1.9682e-03, -2.2231e-04),
    12: (-4.7327, 6.1338e-02, -6.579e-02, 2.3906e-02, -5.5707e-03, 1.3026e-03, -2.1508e-04, 1.4314e-05),
    13: (-27.352, -4.9362e-02, -3.5616e-02, 2.7124e-02, -6.9693e-03, 8.9929e-04, -5.9138e-05, 1.5854e-06),
    14: (-9.5634, -6.1926e-02, 1.7655e-02, -3.8227e-03, 5.3389e-04, -5.0235e-05, 2.8351e-06, -6.3544e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9810880B2/embodiment-4")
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
