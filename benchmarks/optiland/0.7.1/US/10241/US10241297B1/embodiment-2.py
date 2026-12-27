"""US10241297B1/embodiment-2: miniature camera lens, 7 elements, 3.884 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.884 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (-19.252, 0.22, (1.9229, 20.88)),
    (-173.367, 0.025, None),
    (2.263, 0.456, (1.755, 51.16)),
    (13.305, 0.5, None),  # 5
    (33.976, 0.21, (1.6355, 23.97)),
    (6.242, 0.104, None),
    (-12.951, 0.313, (1.6613, 20.37)),
    (-10.817, 0.508, None),
    (-2.451, 0.762, (1.5352, 56.09)),  # 10
    (-1.036, 0.03, None),
    (7.806, 0.605, (1.5352, 56.09)),
    (5.152, 0.05, None),
    (3.139, 0.32, (1.6713, 19.24)),
    (1.204, 0.694, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.0894e-02, 5.2251e-03, -3.0812e-03, -6.3365e-02, 5.98e-02, 1.0996e-02, -2.3444e-02),
    3: (0.0, 3.9835e-02, -5.7689e-02, 2.9694e-02, -2.6775e-02, -5.1668e-02, 1.1093e-01, -5.3792e-02),
    4: (1.2816, 4.4529e-02, -6.318e-02, 8.5047e-02, -4.0405e-02, -5.8604e-02, 1.2086e-01, -5.1187e-02),
    5: (81.31, -3.8171e-02, 6.312e-02, -8.9085e-02, 1.6826e-01, -3.0101e-02, -1.6522e-01, 1.3279e-01),
    6: (0.0, -1.1701e-01, -4.7703e-02, 5.8226e-02, -5.4432e-03, 9.1618e-03, 0.0, 0.0),
    7: (0.0, -1.8405e-02, 4.3772e-03, 2.1272e-02, -4.8096e-03, -8.6857e-03, 0.0, 0.0),
    8: (0.64724, -2.161e-02, 5.9415e-02, 6.2568e-03, -1.9458e-02, 3.4262e-03, 5.071e-03, -6.4301e-03),
    9: (6.4584, -5.8958e-02, 3.6478e-02, -6.4882e-03, 1.187e-02, 1.8989e-03, -7.5893e-04, -7.325e-04),
    10: (-0.51899, 1.744e-02, 1.7718e-02, 6.0755e-04, -1.6566e-03, -3.929e-04, 1.7883e-04, -2.1722e-05),
    11: (-3.121, -5.6834e-02, 3.9253e-02, -5.0469e-03, -4.2653e-04, -7.2201e-05, -1.5423e-05, 5.6136e-06),
    12: (0.96213, -8.4773e-03, -1.0092e-03, -2.1955e-04, -5.5113e-05, -1.1168e-05, 2.9079e-06, 3.9635e-07),
    13: (-1.4115, -1.4363e-02, -2.1962e-03, 1.6589e-04, -8.7139e-05, 3.9493e-06, 1.2994e-06, -7.0462e-08),
    14: (-4.6013, -3.8987e-02, 3.9284e-03, -2.5174e-04, 1.654e-05, 3.3911e-06, -2.905e-07, -6.1408e-08),
    15: (-5.7265, -2.655e-02, 3.2793e-03, -3.023e-05, -2.0107e-05, 9.2105e-08, 8.1821e-08, -5.6427e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241297B1/embodiment-2")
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
