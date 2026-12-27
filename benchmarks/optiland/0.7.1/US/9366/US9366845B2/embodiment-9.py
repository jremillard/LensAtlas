"""US9366845B2/embodiment-9: miniature camera lens, 7 elements, 3.94 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.94 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.833, 0.524, (1.571, 50.9)),  # 1
    (18.842, 0.035, None),
    (INF, 0.035, None),  # 3: stop
    (3.177, 0.226, (1.634, 23.8)),
    (1.752, 0.196, None),  # 5
    (4.093, 0.459, (1.544, 55.9)),
    (3.732, 0.146, None),
    (5.034, 0.428, (1.544, 55.9)),
    (-10.294, 0.249, None),
    (-1.831, 0.359, (1.634, 23.8)),  # 10
    (-3.232, 0.069, None),
    (2.231, 0.414, (1.634, 23.8)),
    (2.015, 0.245, None),
    (1.278, 0.612, (1.544, 55.9)),
    (1.223, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.225, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.093252, 9.8768e-04, -2.0147e-02, 4.4855e-02, -7.0722e-02, 4.8304e-02, -1.9692e-02, 0.0),
    2: (-84.787, -1.3431e-01, 3.4294e-01, -5.1264e-01, 3.9681e-01, -1.4209e-01, 6.1719e-03, 0.0),
    4: (-31.108, -1.7399e-01, 4.0378e-01, -5.1653e-01, 3.8741e-01, -1.5779e-01, 3.6747e-02, 0.0),
    5: (-13.832, 1.1721e-01, -2.3068e-01, 4.965e-01, -5.7138e-01, 3.2529e-01, -5.5559e-02, 0.0),
    6: (-1.9985, -4.505e-03, -2.3872e-02, 2.7032e-02, -4.4869e-02, 3.2373e-02, -5.6086e-03, 0.0),
    7: (-8.8924, -1.8163e-03, -7.1557e-03, -5.8409e-03, -1.2658e-02, -6.6514e-07, 0.0, 0.0),
    8: (-49.073, -1.446e-02, -2.9994e-02, -1.4724e-02, 4.1849e-03, 5.7789e-07, 0.0, 0.0),
    9: (-74.884, -1.0542e-01, 1.2028e-01, -1.0432e-01, -1.1771e-01, 3.0728e-01, -2.0461e-01, 4.5153e-02),
    10: (0.77111, -3.7164e-02, 2.7725e-01, -4.1641e-01, 3.9853e-01, -1.718e-01, 2.4453e-02, 0.0),
    11: (-1.1979, -1.7856e-01, 2.6623e-01, -2.9951e-01, 2.1875e-01, -8.0616e-02, 1.155e-02, 0.0),
    12: (-9.9793, -4.3061e-02, 3.6984e-02, -8.2847e-02, 5.0458e-02, -1.8292e-02, 3.0175e-03, 0.0),
    13: (-16.998, -1.3672e-02, 1.0448e-02, -2.6832e-02, 1.1234e-02, -1.7063e-03, 8.1733e-05, 0.0),
    14: (-2.7718, -3.778e-01, 1.9095e-01, -5.8437e-02, 1.3526e-02, -2.2714e-03, 2.3117e-04, -1.0297e-05),
    15: (-1.8207, -2.826e-01, 1.6721e-01, -7.5159e-02, 2.2733e-02, -4.1799e-03, 4.1498e-04, -1.6947e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-9")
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
