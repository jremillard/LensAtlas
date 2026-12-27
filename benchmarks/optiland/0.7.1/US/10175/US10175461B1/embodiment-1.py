"""US10175461B1/embodiment-1: wide-angle lens, 6 elements, 1.902 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.902 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (3.707, 0.298, (1.544, 56)),
    (1.027, 0.514, None),
    (-8.964, 0.262, (1.65, 21.4)),
    (-7.288, 0.109, None),  # 5
    (INF, -0.019, None),  # 6: stop
    (2.755, 0.595, (1.544, 56)),
    (-1.025, 0.028, None),
    (2.805, 0.243, (1.65, 21.4)),
    (1.135, 0.136, None),  # 10
    (8.006, 0.877, (1.544, 56)),
    (-1.289, 0.721, None),
    (-5.062, 0.308, (1.65, 21.4)),
    (1.582, 0.264, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (2.5708, 1.4115e-02, 1.0027e-01, -1.729e-01, 1.4304e-01, -6.1235e-02, 1.0963e-02),
    3: (-0.36591, 1.7208e-01, 3.8341e-01, 1.579e-01, 9.2949e-01, -3.9031e+00, 7.1675e+00),
    4: (141.28, -2.2807e-01, 5.679e-03, -5.4852e-01, 2.2361e+00, -2.8883e+00, 2.6282e+00),
    5: (91.079, -2.0772e-01, -2.1946e-01, 5.0992e-02, 1.1123e+01, -4.0827e+01, 5.2772e+01),
    7: (-1.9131, -2.348e-02, -5.3288e-01, 2.7965e+00, -1.0727e+01, 2.3166e+01, -1.8168e+01),
    8: (-2.6566, -6.943e-03, -1.4222e+00, 4.8118e+00, -1.0506e+01, 1.1634e+01, -3.9539e+00),
    9: (8.8458, -4.4931e-01, -5.2471e-01, 2.7367e+00, -7.5253e+00, 1.0598e+01, -5.6839e+00),
    10: (-7.7049, -6.2864e-02, -7.9497e-02, 2.8358e-01, -3.8051e-01, 3.1313e-01, -1.2103e-01),
    11: (-1.1811, 6.754e-03, 6.9941e-02, -7.0811e-02, 5.993e-02, -1.7155e-02, -1.369e-03),
    12: (-0.89914, 3.1845e-02, -7.1807e-02, 1.2517e-01, -1.6161e-01, 9.904e-02, -1.116e-03),
    13: (12.07, -4.2305e-01, 4.1613e-01, -2.6934e-01, 2.373e-02, 2.2149e-02, 0.0),
    14: (-17.129, -1.8983e-01, 1.4482e-01, -7.6514e-02, 1.827e-02, -1.59e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175461B1/embodiment-1")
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
