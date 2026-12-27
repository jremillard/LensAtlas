"""US10444471B2/embodiment-5: miniature camera lens, 7 elements, 3.76 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.76 / 1.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.44, 0.322, (1.614, 26)),  # 1
    (1.915, 0.41, None),
    (INF, -0.309, None),  # 3: stop
    (1.845, 0.643, (1.544, 56)),
    (-7.798, 0.049, None),  # 5
    (-130.605, 0.2, (1.639, 23.2)),
    (6.596, 0.473, None),
    (10.0, 0.379, (1.669, 19.5)),
    (5.435, 0.178, None),
    (-3.642, 0.781, (1.544, 56)),  # 10
    (-1.601, 0.02, None),
    (3.118, 0.393, (1.669, 19.5)),
    (3.411, 0.55, None),
    (2.677, 0.386, (1.582, 30.2)),
    (1.181, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.218, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1295, -3.5787e-02, -5.505e-03, 1.7269e-02, -1.6848e-02, 6.1493e-03, -8.8348e-04, 0.0),
    2: (-3.309, -6.1801e-02, -2.579e-02, 1.0299e-01, -9.2257e-02, 4.2224e-02, -8.7108e-03, 0.0),
    4: (-1.0905, -6.2998e-02, -1.3052e-02, 4.6925e-02, -1.6789e-02, 2.2772e-03, 0.0, 0.0),
    5: (-80.462, -9.0767e-02, 1.0475e-01, -5.5722e-02, -1.3784e-02, 3.024e-02, -8.7906e-03, 0.0),
    6: (-90.0, -9.9471e-02, 2.1855e-01, -1.4071e-01, -7.747e-03, 4.7554e-02, -1.4587e-02, 0.0),
    7: (-82.43, -4.7808e-02, 1.224e-01, -1.2054e-01, 5.9297e-02, -2.4354e-02, 8.8452e-03, 0.0),
    8: (-35.222, -1.7545e-01, 3.8363e-02, -1.0213e-01, 1.4624e-01, -1.3013e-01, 6.6723e-02, -1.2654e-02),
    9: (-4.721, -1.3861e-01, 4.0823e-02, -1.9594e-02, -2.5238e-02, 4.0826e-02, -1.6999e-02, 2.3449e-03),
    10: (-6.4424, -5.2252e-02, 8.2807e-02, -1.0883e-01, 5.8296e-02, -9.567e-03, 0.0, 0.0),
    11: (-0.72506, -9.9064e-02, 2.5437e-01, -3.6928e-01, 3.1622e-01, -1.5467e-01, 3.9701e-02, -4.0358e-03),
    12: (-48.735, 1.0865e-01, -1.3823e-01, 8.2329e-02, -2.8137e-02, 4.6637e-03, -2.8668e-04, 0.0),
    13: (0.65409, 7.9513e-03, -8.5411e-02, 6.237e-02, -2.4777e-02, 5.3295e-03, -5.7458e-04, 2.4183e-05),
    14: (-1.5493, -2.847e-01, 1.0987e-01, -3.2557e-02, 8.8401e-03, -1.6072e-03, 1.557e-04, -6.0805e-06),
    15: (-4.0869, -1.5172e-01, 7.3366e-02, -2.478e-02, 5.4969e-03, -7.352e-04, 5.2962e-05, -1.5701e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10444471B2/embodiment-5")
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
