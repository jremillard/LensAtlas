"""US10310230B2/embodiment-2: camera lens, 5 elements, 11.3 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.3 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.433, None),  # 1: stop
    (3.484, 2.09, (1.545, 56.1)),
    (-9.022, 0.277, None),
    (-3.373, 0.23, (1.614, 26)),
    (11.635, 0.845, None),  # 5
    (3.649, 0.421, (1.614, 26)),
    (5.62, 0.082, None),
    (INF, 0.05, None),
    (6.247, 2.15, (1.661, 20.3)),
    (7.356, 0.79, None),  # 10
    (-10.086, 0.409, (1.566, 37.4)),
    (-47.592, 1.26, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.506, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.16091, -1.0566e-03, 7.2228e-04, -3.7332e-04, 6.1919e-05, -5.7886e-06, 0.0, 0.0),
    3: (-4.3538, 6.2591e-03, 1.0033e-02, -1.3271e-02, 6.4992e-03, -1.4776e-03, 1.2849e-04, 0.0),
    4: (-1.89, 3.6587e-02, -1.0173e-02, 1.5192e-03, 6.5961e-04, 1.5008e-04, -2.0562e-04, 3.3825e-05),
    5: (44.263, -4.415e-03, -1.1591e-02, 1.7197e-02, -9.9107e-03, 3.8468e-03, -8.8967e-04, 8.1296e-05),
    6: (-10.0, -4.607e-02, 9.3247e-04, 6.192e-03, -1.657e-03, 1.8526e-04, -1.6584e-05, 0.0),
    7: (-6.222, -8.8893e-02, 9.5148e-02, -6.5328e-02, 2.4433e-02, -4.6175e-03, 3.4234e-04, 0.0),
    9: (6.6419, -4.3802e-02, 8.2435e-02, -6.3491e-02, 2.4059e-02, -4.6637e-03, 3.6971e-04, 0.0),
    10: (-0.99931, -9.6079e-03, 1.9819e-02, -1.2289e-02, 3.7715e-03, -6.3941e-04, 5.6632e-05, 0.0),
    11: (-3.1881, -7.6608e-02, 3.4951e-02, -1.3029e-02, 1.8425e-03, -6.6591e-05, 0.0, 0.0),
    12: (50.0, -5.781e-02, 2.4175e-02, -8.9003e-03, 1.6801e-03, -1.3293e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310230B2/embodiment-2")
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
