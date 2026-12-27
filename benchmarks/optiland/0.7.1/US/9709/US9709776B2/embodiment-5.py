"""US9709776B2/embodiment-5: miniature camera lens, 6 elements, 6.91 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.91 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.464, None),  # 1: stop
    (2.065, 1.038, (1.544, 56)),
    (117.832, 0.162, None),
    (11.22, 0.174, (1.639, 23.5)),
    (3.191, 0.48, None),  # 5
    (-9.505, 0.314, (1.639, 23.5)),
    (-13.347, 0.777, None),
    (58.409, 0.847, (1.544, 56)),
    (-8.955, 1.311, None),
    (28.954, 0.538, (1.53, 55.8)),  # 10
    (2.336, 0.136, None),
    (18.159, 0.671, (1.66, 20.4)),
    (-69.232, 0.32, None),
    (INF, 0.224, (1.517, 64.2)),
    (INF, 0.24, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.066026, 4.6153e-03, -1.0131e-03, 9.068e-03, -5.8063e-03, 2.0279e-03, 0.0, 0.0),
    3: (-90.0, -6.9674e-03, 1.2489e-04, 1.2745e-01, -1.8417e-01, 1.1595e-01, -2.8834e-02, 0.0),
    4: (82.722, -8.4746e-02, 1.4275e-01, 7.6595e-02, -3.0862e-01, 2.3143e-01, -6.5222e-02, 0.0),
    5: (-3.4351, -4.3567e-02, 1.8481e-01, -4.8418e-02, -7.3777e-02, 2.7008e-02, 0.0, 0.0),
    6: (45.463, -1.3409e-02, 4.9674e-02, 8.2393e-02, -1.2616e-01, 7.321e-02, -1.7538e-02, 0.0),
    7: (90.0, -4.3843e-03, 3.4562e-02, 4.3081e-02, -6.777e-02, 4.0342e-02, -8.9785e-03, 0.0),
    8: (-65.486, 7.6047e-03, 1.2283e-02, -1.7263e-03, 0.0, 0.0, 0.0, 0.0),
    9: (12.606, 7.3818e-04, 5.4036e-03, 1.0641e-03, 0.0, 0.0, 0.0, 0.0),
    10: (90.0, -1.302e-01, -3.0898e-02, 4.7912e-02, -1.8885e-02, 1.9467e-03, 7.6725e-04, -1.712e-04),
    11: (-0.31661, -1.6401e-01, 2.6925e-02, 1.9969e-02, -1.4977e-02, 4.3077e-03, -5.7821e-04, 2.9477e-05),
    12: (-42.455, -4.4497e-02, 6.2257e-02, -3.0313e-02, 7.7447e-03, -1.129e-03, 9.4109e-05, -3.9279e-06),
    13: (-90.0, -3.2959e-02, 4.7905e-02, -2.0905e-02, 4.5623e-03, -5.5543e-04, 3.8858e-05, -1.5115e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709776B2/embodiment-5")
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
