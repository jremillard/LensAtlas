"""US12800881B2/embodiment-8: wide-angle lens, 6 elements, 3.01 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.01 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.1858, 0.947, (1.535, 56)),  # 1
    (14.0764, 2.517, None),
    (INF, 0.088, None),  # 3: stop
    (29.8248, 1.154, (1.526, 56)),
    (-4.364, 0.05, None),  # 5
    (-6.9881, 0.566, (1.616, 23.5)),
    (22.004, 0.346, None),
    (8.0568, 2.311, (1.54, 44.8)),
    (6.31, 0.077, None),
    (3.7288, 2.7, (1.526, 56)),  # 10
    (-2.7486, -1.384, None),
    (INF, 1.434, None),
    (2.8781, 1.127, (1.616, 23.5)),
    (1.7632, 2.588, None),
    (INF, 0.4, (1.508, 64.2)),  # 15
    (INF, 0.079, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.575787, 3.60085e-02, -6.08205e-03, 8.9766e-04, -9.14054e-05, 5.99164e-06, -2.25252e-07, 3.69336e-09),
    2: (-90.0, 4.56332e-02, -4.19e-03, 6.35538e-04, -1.24005e-04, 4.52412e-05, -5.40241e-06, 0.0),
    4: (0.250869, 2.17666e-03, -3.70914e-03, 1.51877e-03, -9.22258e-04, 0.0, 0.0, 0.0),
    5: (-1.00088, -1.0698e-02, -4.14333e-03, -3.88842e-03, 1.62035e-03, -2.18813e-04, 0.0, 0.0),
    6: (-17.7555, -3.40695e-02, 6.26392e-03, -5.16279e-03, 1.39133e-03, -6.26227e-05, 0.0, 0.0),
    7: (85.0069, -3.06702e-02, 1.34539e-02, -3.16434e-03, 4.12366e-04, -2.34653e-05, 0.0, 0.0),
    8: (2.57203, -2.00201e-02, 6.30447e-03, -1.04634e-03, 8.10918e-05, -2.32749e-06, 0.0, 0.0),
    9: (2.32846, -9.10238e-02, 2.55689e-02, -5.13374e-03, 7.02883e-04, -6.18293e-05, 3.02731e-06, -6.10144e-08),
    10: (-0.97424, -7.68392e-02, 2.21235e-02, -4.15033e-03, 5.21105e-04, -4.18726e-05, 1.9091e-06, -3.69503e-08),
    11: (-0.52138, 2.23451e-02, -3.22079e-03, 4.51889e-04, -4.78593e-05, 4.03873e-06, -2.17866e-07, 5.18858e-09),
    13: (-1.20439, -1.42887e-02, 4.17349e-03, -1.02974e-03, 1.52991e-04, -1.43259e-05, 7.69339e-07, -1.79783e-08),
    14: (-3.90767, 8.78305e-04, 8.30734e-04, -2.73542e-04, 3.24196e-05, -1.90469e-06, 5.11725e-08, -4.6964e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-8")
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
