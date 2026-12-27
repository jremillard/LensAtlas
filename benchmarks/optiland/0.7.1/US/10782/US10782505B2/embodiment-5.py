"""US10782505B2/embodiment-5: miniature camera lens, 6 elements, 6.11 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.11 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.59, None),  # 1: stop
    (2.001, 0.176, (1.545, 56)),
    (1.852, 0.019, None),
    (1.656, 1.102, (1.545, 56)),
    (-12.629, 0.207, None),  # 5
    (105.753, 0.216, (1.688, 18.7)),
    (3.257, 0.611, None),
    (18.407, 0.232, (1.544, 56)),
    (3.735, 0.712, None),
    (-10.203, 0.495, (1.688, 18.7)),  # 10
    (-3.871, 0.924, None),
    (-3.126, 0.301, (1.534, 55.9)),
    (-26.637, 0.278, None),
    (INF, 0.102, (1.517, 64.2)),
    (INF, 0.416, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.34755, -1.9752e-03, 4.3369e-03, 1.2596e-03, 3.4002e-04, -6.9981e-04, 0.0, 0.0),
    3: (-0.18281, 1.0401e-02, -4.0659e-02, 4.7444e-02, -1.8086e-02, 1.4057e-03, 0.0, 0.0),
    4: (0.010323, 1.2072e-02, -4.5312e-02, 3.8229e-02, -1.3155e-02, 1.8481e-04, 3.3685e-04, 0.0),
    5: (-90.0, -1.6784e-02, 1.5765e-02, 2.7856e-03, -7.7414e-03, 2.4432e-03, 6.9461e-05, 0.0),
    6: (-65.735, -1.1005e-01, 2.5024e-01, -1.564e-01, 1.8075e-02, 1.9089e-02, -5.472e-03, 0.0),
    7: (-35.792, 3.1402e-02, 1.2039e-01, 7.6367e-02, -1.6332e-01, 8.3971e-02, 0.0, 0.0),
    8: (2.2728, -1.1651e-01, 2.6839e-01, -1.6116e-01, 3.01e-02, 1.1755e-02, -5.3477e-03, 0.0),
    9: (-30.531, -1.6991e-02, 1.5787e-01, -6.5293e-02, -3.0079e-02, 3.8093e-02, -1.1115e-02, 0.0),
    10: (38.81, -6.1389e-02, -3.2044e-02, 2.7393e-02, -2.4002e-02, 5.2993e-03, -1.3836e-03, 2.6258e-05),
    11: (4.3885, -3.2645e-02, -2.0953e-02, 1.5463e-02, -8.652e-03, 1.3712e-03, -1.2212e-04, 0.0),
    12: (-8.0952, -1.2019e-01, 3.3627e-02, 6.6521e-03, -9.7286e-03, 3.518e-03, -5.2513e-04, 0.0),
    13: (-26.636, -1.1438e-01, 3.7021e-02, -7.4968e-03, -1.2315e-04, 3.7273e-04, -7.833e-05, 5.8744e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782505B2/embodiment-5")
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
