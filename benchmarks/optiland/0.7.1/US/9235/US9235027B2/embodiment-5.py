"""US9235027B2/embodiment-5: miniature camera lens, 6 elements, 3.79 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.29, None),  # 1: stop
    (1.661, 0.53, (1.544, 55.9)),
    (9.488, 0.091, None),
    (2.395, 0.25, (1.64, 23.3)),
    (1.446, 0.448, None),  # 5
    (7.57, 0.469, (1.544, 55.9)),
    (-3.783, 0.416, None),
    (-0.783, 0.327, (1.64, 23.3)),
    (-1.111, 0.03, None),
    (1.582, 0.513, (1.544, 55.9)),  # 10
    (3.715, 0.52, None),
    (-2.783, 0.32, (1.535, 55.7)),
    (18.229, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.279, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11848, -1.5217e-03, 3.2135e-02, -4.6992e-02, 5.1022e-02, -2.4081e-02, -2.0016e-03, -7.0639e-04),
    3: (40.101, -1.2665e-01, 3.0414e-01, -3.7046e-01, 2.3379e-01, -8.4477e-02, 5.9927e-04, -1.1309e-05),
    4: (-25.829, -9.1181e-02, 2.0535e-01, -1.8078e-01, 3.2837e-02, -5.5264e-03, 2.4583e-03, 1.3719e-09),
    5: (-4.4683, -5.4365e-02, 1.9652e-01, -1.3093e-01, 1.4682e-02, 2.2145e-02, -5.9433e-03, -3.6045e-10),
    6: (16.709, -6.2951e-02, 2.1528e-02, -9.1208e-02, 9.2006e-02, -2.7971e-02, 3.7774e-02, -2.181e-02),
    7: (4.4698, -3.7903e-02, 7.8415e-02, -2.052e-01, 3.2023e-01, -3.1904e-01, 1.9692e-01, -4.811e-02),
    8: (-2.8741, -4.3638e-03, 3.6416e-02, 1.3866e-02, -6.0749e-03, -5.436e-04, -7.8736e-04, -4.7704e-07),
    9: (-1.0053, 9.7826e-02, -1.442e-02, 2.5114e-02, -6.2422e-03, -5.2653e-04, 1.1945e-05, 0.0),
    10: (-11.436, 5.1284e-02, -1.7255e-01, 1.5201e-01, -8.2056e-02, 2.4838e-02, -3.7282e-03, 2.1448e-04),
    11: (-5.151, 3.7167e-02, -1.4244e-01, 1.0769e-01, -4.6802e-02, 1.246e-02, -1.8686e-03, 1.1843e-04),
    12: (0.17391, 1.4839e-03, -7.9218e-02, 7.6806e-02, -2.823e-02, 5.2176e-03, -4.7994e-04, 1.727e-05),
    13: (0.70381, -7.1133e-02, -1.3458e-02, 3.1633e-02, -1.4855e-02, 3.2609e-03, -3.4244e-04, 1.3777e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235027B2/embodiment-5")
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
