"""US11016270B2/embodiment-5: wide-angle lens, 7 elements, 3.19 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.19 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.535, 0.38, (1.544, 56)),  # 1
    (5.243, 0.05, None),
    (INF, 0.133, None),  # 3: stop
    (-6.648, 0.425, (1.544, 56)),
    (-2.006, -0.038, None),  # 5
    (INF, 0.068, None),
    (3.829, 0.2, (1.7, 17.9)),
    (2.164, 0.196, None),
    (56.628, 0.396, (1.559, 40.4)),
    (2.656, 0.03, None),  # 10
    (1.57, 0.379, (1.544, 56)),
    (5.737, 0.236, None),
    (-2.919, 0.875, (1.544, 56)),
    (-0.932, 0.03, None),
    (2.694, 0.597, (1.559, 40.4)),  # 15
    (0.791, 0.729, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.6728, 1.9482e-02, -2.943e-01, 1.6178e+00, -5.7957e+00, 1.2712e+01, -1.7328e+01, 1.4242e+01, -6.4516e+00, 1.2368e+00),
    2: (-12.715, -6.8755e-02, 7.1212e-02, -7.1568e-01, 2.2182e+00, -3.5659e+00, 2.2195e+00, 1.3092e+00, -2.5795e+00, 1.025e+00),
    4: (0.6789, -5.438e-02, -5.9484e-01, 4.5272e+00, -2.3011e+01, 7.277e+01, -1.4353e+02, 1.7223e+02, -1.1523e+02, 3.2974e+01),
    5: (-4.8302, 3.8866e-02, -1.0237e+00, 4.2948e+00, -1.3171e+01, 2.9957e+01, -4.7848e+01, 4.9329e+01, -2.9066e+01, 7.3758e+00),
    7: (-30.062, 4.4941e-02, -6.7146e-01, 1.9957e+00, -4.2536e+00, 7.1202e+00, -9.104e+00, 7.9012e+00, -4.022e+00, 8.9233e-01),
    8: (-5.9389, -8.4901e-02, 1.8589e-01, -9.1708e-01, 2.4799e+00, -3.9537e+00, 3.8852e+00, -2.332e+00, 7.81e-01, -1.1117e-01),
    9: (99.0, -4.7672e-02, 2.3429e-01, -5.9977e-01, 1.1705e+00, -2.0712e+00, 2.611e+00, -1.9987e+00, 8.1944e-01, -1.3715e-01),
    10: (-44.241, -3.3048e-01, 6.8277e-01, -1.2151e+00, 1.7375e+00, -1.9523e+00, 1.5269e+00, -7.5299e-01, 2.0844e-01, -2.4522e-02),
    11: (-19.55, 1.6938e-02, -4.0114e-01, 9.4919e-01, -1.7448e+00, 1.9654e+00, -1.3134e+00, 5.2116e-01, -1.1471e-01, 1.0818e-02),
    12: (-57.018, 1.1612e-01, -2.0825e-01, 2.5143e-01, -3.5339e-01, 4.0498e-01, -2.9982e-01, 1.262e-01, -2.7205e-02, 2.3306e-03),
    13: (-4.9295, -2.1233e-03, 5.1161e-02, -5.3424e-02, 2.3682e-01, -3.6038e-01, 2.4361e-01, -8.6298e-02, 1.5928e-02, -1.2188e-03),
    14: (-1.3814, 5.0961e-02, 7.1218e-02, -3.33e-01, 4.716e-01, -3.5659e-01, 1.5964e-01, -4.1951e-02, 5.947e-03, -3.5016e-04),
    15: (-97.797, -1.3474e-02, -1.4272e-01, 1.6365e-01, -1.034e-01, 3.6611e-02, -6.9411e-03, 6.1374e-04, -9.9978e-06, -1.2107e-06),
    16: (-4.1421, -7.9407e-02, 3.96e-02, -1.6032e-02, 4.622e-03, -9.448e-04, 1.3299e-04, -1.2212e-05, 6.5576e-07, -1.5508e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016270B2/embodiment-5")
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
