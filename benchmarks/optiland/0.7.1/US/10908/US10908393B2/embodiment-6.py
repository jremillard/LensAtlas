"""US10908393B2/embodiment-6: wide-angle lens, 7 elements, 2.59 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.59 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.987, 0.2, (1.559, 40.4)),  # 1
    (4.811, 0.8, None),
    (-168.539, 0.243, (1.642, 22.5)),
    (-13.45, 0.687, None),
    (INF, -0.369, None),  # 5: stop
    (1.905, 0.852, (1.544, 56)),
    (-2.538, 0.341, None),
    (98.094, 0.2, (1.671, 19.5)),
    (2.542, 0.12, None),
    (2.98, 0.347, (1.544, 56)),  # 10
    (4.439, 0.505, None),
    (INF, 0.426, (1.544, 56)),
    (-1.038, 0.234, None),
    (9.834, 0.25, (1.559, 40.4)),
    (0.921, 0.6, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-41.547, 1.639e-01, -1.8396e-01, 1.427e-01, -7.8204e-02, 2.9012e-02, -6.7915e-03, 8.699e-04, -3.7188e-05, -1.7776e-06),
    2: (5.5345, 2.137e-01, -9.2882e-02, -2.4413e-01, 6.8136e-01, -8.4602e-01, 5.9588e-01, -2.3945e-01, 4.9152e-02, -3.7126e-03),
    3: (90.0, -1.2602e-01, 1.3688e-01, -5.0029e-01, 1.0284e+00, -1.3017e+00, 1.0187e+00, -4.7271e-01, 1.1946e-01, -1.2731e-02),
    4: (-85.448, -1.6075e-01, 2.5106e-01, -8.6338e-01, 2.0413e+00, -2.996e+00, 2.7312e+00, -1.5012e+00, 4.5713e-01, -5.9216e-02),
    6: (-5.5398, 4.411e-02, -7.5758e-03, 3.7818e-02, -5.3096e-02, 1.4782e-02, 1.9911e-02, -2.1803e-03, -1.4052e-02, 6.3344e-03),
    7: (-1.9885, 1.8701e-02, -5.1818e-02, 6.1134e-02, -4.1821e-02, 4.2456e-04, 3.3802e-02, -1.4127e-03, -3.2063e-02, 1.5837e-02),
    8: (-83.883, 1.2181e-01, -3.9314e-01, 4.5891e-01, -2.7188e-01, 3.3152e-02, 3.7634e-02, -5.5118e-03, -9.6964e-03, 5.2138e-03),
    9: (3.2321, 1.2724e-01, -5.0698e-01, 6.1782e-01, 6.8228e-01, -4.2317e+00, 7.5828e+00, -6.973e+00, 3.3026e+00, -6.3905e-01),
    10: (-31.534, 3.441e-02, -1.8171e-01, 3.5826e-01, -1.2665e-01, -5.2256e-01, 9.5517e-01, -7.0999e-01, 2.4927e-01, -3.5248e-02),
    11: (-75.508, -4.4873e-02, -2.8717e-01, 1.0078e+00, -2.3699e+00, 3.802e+00, -3.9075e+00, 2.4415e+00, -8.2225e-01, 1.1121e-01),
    12: (0.0, -1.9997e-02, 2.9946e-01, -8.2123e-01, 1.4357e+00, -1.7732e+00, 1.4714e+00, -7.7538e-01, 2.2982e-01, -2.8602e-02),
    13: (-4.3296, 1.3232e-01, 3.2964e-02, -2.3873e-01, 5.1013e-01, -5.5666e-01, 3.2657e-01, -1.0616e-01, 1.8133e-02, -1.2686e-03),
    14: (16.997, -1.7388e-02, -1.3451e-01, 1.691e-01, -9.1063e-02, 2.536e-02, -3.1995e-03, -4.3849e-05, 5.3778e-05, -3.9517e-06),
    15: (-5.3548, -1.0225e-01, 4.4459e-02, -1.0942e-02, 8.7267e-04, 3.7111e-04, -1.7302e-04, 3.7162e-05, -4.2762e-06, 2.0282e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908393B2/embodiment-6")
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
