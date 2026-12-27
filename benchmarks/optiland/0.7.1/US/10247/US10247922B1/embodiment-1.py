"""US10247922B1/embodiment-1: miniature camera lens, 7 elements, 3.869 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.869 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.765, 0.245, (1.6509, 21.52)),
    (1.261, 0.106, None),
    (1.904, 0.42, (1.5352, 56.09)),
    (14.155, 0.06, None),  # 5
    (5.232, 0.481, (1.5352, 56.09)),
    (-98.174, 0.655, None),
    (10.014, 0.358, (1.6613, 20.37)),
    (4.619, 0.412, None),
    (-4.286, 0.548, (1.8513, 40.1)),  # 10
    (-1.172, 0.035, None),
    (-17.608, 0.349, (1.5352, 56.09)),
    (2.419, 0.04, None),
    (2.349, 0.26, (1.8211, 24.06)),
    (1.243, 0.761, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.6583, -6.2146e-02, 3.0066e-02, -3.0214e-03, -4.2498e-02, 4.021e-02, -6.051e-03, -3.6796e-03),
    3: (-3.8103, -1.5723e-02, -1.4842e-02, 6.6676e-03, -6.6041e-03, -1.5829e-02, 1.1523e-02, -8.2184e-04),
    4: (-1.8622, -4.7256e-02, 3.1112e-02, 5.5521e-03, -1.8982e-02, 1.5795e-04, 3.5837e-03, -7.1588e-03),
    5: (139.15, -5.1055e-02, 5.2092e-02, -7.9441e-03, 1.9001e-02, -3.5729e-03, -1.2522e-02, -1.3683e-03),
    6: (-0.74063, -3.5532e-02, 2.9106e-02, 5.8202e-03, -9.8907e-04, -5.1382e-04, 8.2097e-04, -1.1946e-03),
    7: (0.0, -4.441e-02, 1.2065e-03, -9.8456e-03, 4.8875e-03, 2.7625e-03, -9.9164e-04, 5.9633e-04),
    8: (-24.816, -1.1946e-01, 1.0207e-02, -6.7872e-03, 1.0738e-02, -2.2265e-03, 8.0799e-05, 3.8268e-05),
    9: (0.10402, -1.0235e-01, 1.5398e-02, 4.1227e-05, 8.5719e-05, 2.2527e-05, 2.891e-06, 0.0),
    10: (5.3417, -7.6578e-04, 2.0125e-02, -6.2316e-03, 2.8095e-04, 3.1505e-05, 1.2313e-04, -8.3324e-05),
    11: (-4.799, -5.8447e-02, 3.3814e-02, -3.435e-03, -3.597e-04, 7.7141e-06, 2.1883e-05, -2.9553e-06),
    12: (0.0, -1.5272e-02, 1.5001e-03, -5.173e-05, 6.6271e-05, -2.8596e-06, 1.3124e-05, -3.2146e-06),
    13: (-31.307, -5.8245e-03, -1.474e-03, 9.8645e-05, -6.2403e-06, -1.3296e-05, 4.6904e-07, 5.2281e-08),
    14: (-6.841, -2.5691e-02, 1.3543e-03, 2.6626e-04, -1.2498e-05, -4.1432e-06, -6.0057e-07, 8.1435e-08),
    15: (-5.5267, -3.2361e-02, 4.5021e-03, -3.145e-04, 7.9541e-06, 1.5555e-06, -7.9409e-08, -2.566e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247922B1/embodiment-1")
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
