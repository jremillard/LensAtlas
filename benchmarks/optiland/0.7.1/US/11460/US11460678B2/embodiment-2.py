"""US11460678B2/embodiment-2: wide-angle lens, 7 elements, 1.46 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.46 / 2.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.213, 0.852, (1.544, 56)),  # 1
    (1.594, 0.868, None),
    (4.82, 0.458, (1.621, 23.6)),
    (9.803, 0.266, None),
    (INF, -0.042, None),  # 5: stop
    (4.048, 0.426, (1.591, 27.2)),
    (-14.666, 0.028, None),
    (INF, 0.007, None),
    (3.402, 0.716, (1.544, 56)),
    (-2.78, 0.145, None),  # 10
    (-3.019, 0.3, (1.698, 16.3)),
    (-98.66, 0.076, None),
    (1.974, 1.137, (1.544, 56)),
    (-2.716, 0.363, None),
    (24.868, 0.567, (1.705, 14)),  # 15
    (2.785, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-90.0, 5.7453e-02, -2.3092e-02, 7.3024e-03, -1.6738e-03, 2.693e-04, -2.9449e-05, 2.0877e-06, -8.6698e-08, 1.6115e-09),
    2: (-0.87504, 3.3062e-01, -5.3812e-01, 1.2811e+00, -2.0857e+00, 2.1896e+00, -1.4104e+00, 4.9028e-01, -6.5583e-02, -1.9904e-03),
    3: (0.0, -6.5727e-02, -8.8703e-03, 6.5975e-02, -2.904e-01, 7.261e-01, -9.6721e-01, 7.1409e-01, -2.8102e-01, 4.676e-02),
    4: (23.026, 5.6207e-02, 5.9949e-02, 2.2511e-01, -1.3594e+00, 6.4752e+00, -1.7028e+01, 2.5781e+01, -2.2885e+01, 9.5083e+00),
    6: (0.0, 7.3197e-02, 4.6337e-01, -3.0912e+00, 2.5435e+00, 1.2774e+02, -9.4576e+02, 3.0749e+03, -4.9008e+03, 3.1134e+03),
    7: (0.0, -1.6825e-01, 1.3634e+00, -9.508e+00, 5.4559e+01, -2.1243e+02, 5.3713e+02, -8.3959e+02, 7.3464e+02, -2.7521e+02),
    9: (0.0, -1.6259e-01, 1.1525e+00, -5.9318e+00, 2.3993e+01, -6.7181e+01, 1.2434e+02, -1.4457e+02, 9.5458e+01, -2.7357e+01),
    10: (-6.9027, 8.3536e-02, -2.154e+00, 8.6006e+00, -2.416e+01, 4.5339e+01, -5.4971e+01, 4.1537e+01, -1.7574e+01, 3.0378e+00),
    11: (6.5856, 3.3862e-01, -2.7778e+00, 7.8959e+00, -1.6265e+01, 2.4459e+01, -3.1236e+01, 3.3887e+01, -2.3627e+01, 7.0924e+00),
    12: (-1.0, 1.3859e-01, -1.6626e+00, 4.7657e+00, -7.8235e+00, 8.1021e+00, -5.3867e+00, 2.2596e+00, -5.5257e-01, 6.115e-02),
    13: (-6.524, -9.6566e-02, -3.5146e-01, 1.0843e+00, -1.4332e+00, 1.1157e+00, -5.5044e-01, 1.7088e-01, -3.0634e-02, 2.4177e-03),
    14: (0.0, 4.5866e-03, 3.0898e-02, -3.1203e-01, 5.0219e-01, -3.6376e-01, 1.3845e-01, -2.7346e-02, 2.3365e-03, -3.1615e-05),
    15: (0.0, -1.1342e-01, 1.0363e-01, -6.0312e-01, 9.2135e-01, -6.7404e-01, 2.748e-01, -6.4242e-02, 8.0973e-03, -4.2812e-04),
    16: (0.0, -1.904e-02, -1.626e-01, 1.4488e-01, -6.3578e-02, 1.6539e-02, -2.6769e-03, 2.6556e-04, -1.4829e-05, 3.5776e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-2")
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
