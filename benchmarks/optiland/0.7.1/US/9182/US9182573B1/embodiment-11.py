"""US9182573B1/embodiment-11: miniature camera lens, 5 elements, 2.911 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.911 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.144, 0.4, (1.533, 55.7)),  # 1: stop
    (6.267, 0.21, None),
    (2.171, 0.2, (1.65, 21.4)),
    (1.717, 0.16, None),
    (12.313, 0.82, (1.533, 55.7)),  # 5
    (-1.839, 0.31, None),
    (-0.61, 0.25, (1.65, 21.4)),
    (-0.933, 0.03, None),
    (1.026, 0.88, (1.544, 55.9)),
    (1.119, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-12.18, 1.3554e-01, -1.2943e-01, 9.8942e-02, -1.4782e-01, 1.9392e-01, -1.4621e-01, 0.0),
    2: (40.0, -1.3561e-01, 6.1719e-02, -1.2275e-01, -1.4827e-04, 3.2683e-02, -9.0508e-03, -6.436e-02),
    3: (3.2482, -3.819e-01, 1.924e-02, 8.7677e-02, -5.2624e-01, 6.8785e-01, -4.1051e-01, 0.0),
    4: (0.018752, -2.9371e-01, 9.1467e-02, -6.4193e-02, 2.3375e-02, -3.3564e-02, 1.4528e-02, 0.0),
    5: (-38.463, -5.8203e-02, -1.3089e-02, 2.2597e-02, -1.2228e-01, 1.2405e-01, -3.2193e-02, 0.0),
    6: (0.28283, -1.4579e-01, 1.027e-01, -2.1648e-01, 3.1669e-01, -2.0458e-01, 4.9825e-02, 0.0),
    7: (-3.6338, -2.1495e-01, 1.8731e-02, 1.734e-01, -1.9377e-02, -7.81e-02, 2.6728e-02, 0.0),
    8: (-0.88042, 1.8837e-01, -1.3849e-01, 8.4331e-02, 3.7872e-02, -5.2587e-02, 1.342e-02, 0.0),
    9: (-8.345, -7.2934e-02, -4.5297e-02, 4.7443e-02, -2.8826e-02, 9.7845e-03, -1.4443e-03, 0.0),
    10: (-4.2408, -4.7802e-02, 4.0786e-03, 2.11e-03, -1.0548e-03, 1.744e-04, -1.0996e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182573B1/embodiment-11")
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
