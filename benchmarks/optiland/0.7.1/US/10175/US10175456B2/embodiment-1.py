"""US10175456B2/embodiment-1: miniature camera lens, 6 elements, 4.9 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.9 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.469, 0.74, (1.545, 56)),  # 1
    (-41.738, 0.071, None),
    (INF, 0.05, None),  # 3: stop
    (-5.689, 0.21, (1.66, 20.4)),
    (-161.97, 0.091, None),  # 5
    (3.525, 0.25, (1.639, 23.5)),
    (1.905, 0.802, None),
    (10.294, 0.365, (1.66, 20.4)),
    (14.598, 0.538, None),
    (-86.857, 0.342, (1.545, 56)),  # 10
    (3.51, 0.062, None),
    (2.557, 0.602, (1.642, 22.5)),
    (3.088, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.389, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.89578, 2.8975e-02, 1.0889e-02, -2.1823e-02, 2.1205e-02, -1.7592e-02, 0.0, 0.0),
    2: (90.0, 8.1348e-02, -1.6126e-01, 1.3303e-01, -7.1162e-02, 1.3586e-02, 0.0, 0.0),
    4: (-6.1064, 2.9941e-01, -4.7137e-01, 7.299e-01, -5.5653e-01, 1.8673e-01, 0.0, 0.0),
    5: (90.0, 1.89e-01, -1.4466e-01, 5.2692e-01, -3.7483e-01, 2.3072e-01, 0.0, 0.0),
    6: (-52.682, -9.7909e-02, 2.3817e-01, -6.4523e-02, 4.1571e-02, -2.4274e-02, 0.0, 0.0),
    7: (-4.4322, -1.0358e-01, 3.7538e-01, -4.322e-01, 3.9484e-01, -2.0269e-01, 0.0, 0.0),
    8: (42.971, -9.3035e-02, -3.1454e-02, 9.1459e-02, -1.402e-01, 1.0606e-01, -2.8945e-02, 0.0),
    9: (88.453, -7.9168e-02, -6.1501e-02, 1.229e-01, -1.2426e-01, 6.4762e-02, -1.2202e-02, 0.0),
    10: (-1.0, 6.8759e-02, -2.7183e-01, 2.4101e-01, -1.2343e-01, 3.0868e-02, -2.572e-03, 0.0),
    11: (-0.0094271, -4.1894e-02, -7.3129e-02, 6.3341e-02, -3.1045e-02, 7.6548e-03, -7.8085e-04, 0.0),
    12: (-9.9717, -1.8162e-01, 1.4926e-01, -9.3318e-02, 3.7236e-02, -8.8791e-03, 1.1654e-03, -6.4522e-05),
    13: (-11.005, -1.3745e-01, 8.3284e-02, -4.0537e-02, 1.3317e-02, -2.6206e-03, 2.7514e-04, -1.1666e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175456B2/embodiment-1")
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
