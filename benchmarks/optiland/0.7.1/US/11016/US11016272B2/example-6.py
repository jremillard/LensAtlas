"""US11016272B2/example-6: miniature camera lens, 9 elements, 5.92 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.92 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.815, 0.598, (1.5443, 55.9)),  # 1
    (67.083, 0.058, None),  # 2: stop
    (4.022, 0.263, (1.6707, 19.2)),
    (2.673, 0.471, None),
    (14.261, 0.501, (1.5443, 55.9)),  # 5
    (-13.767, 0.122, None),
    (-22.961, 0.362, (1.5443, 55.9)),
    (-17.985, 0.223, None),
    (-13.752, 0.288, (1.5443, 55.9)),
    (-18.168, 0.061, None),  # 10
    (-19.022, 0.317, (1.5443, 55.9)),
    (-6.657, 0.053, None),
    (-4.21, 0.295, (1.6707, 19.2)),
    (-3.953, 0.218, None),
    (-15.182, 1.0, (1.5443, 55.9)),  # 15
    (-21.954, 0.564, None),
    (97.563, 0.749, (1.5443, 55.9)),
    (2.489, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.512, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.02946, -2.714e-03, -1.663e-03, 1.164e-03, -1.063e-03, 3.45e-04, 4.733e-05, -4.035e-05),
    2: (0.0, -1.957e-02, 2.723e-02, -1.951e-02, 6.623e-03, -6.604e-04, 2.511e-05, -7.123e-05),
    3: (-5.839, -3.87e-02, 3.291e-02, -2.135e-02, 5.769e-03, 2.302e-03, -1.69e-03, 2.073e-04),
    4: (-9.739, 2.27e-02, -2.31e-02, 1.561e-02, -7.769e-03, 3.249e-03, 4.927e-04, -4.662e-04),
    5: (0.0, -1.393e-02, -9.645e-03, 4.74e-03, -9.169e-03, 6.106e-03, 7.07e-04, -7.182e-04),
    6: (0.0, -3.558e-02, -1.704e-02, 5.769e-04, 2.046e-03, 4.568e-04, 5.238e-04, -2.333e-04),
    7: (0.0, -3.276e-02, -1.534e-02, 5.282e-03, 5.902e-04, 4.955e-04, 1.797e-04, -7.4e-05),
    8: (0.0, -3.589e-02, -1.47e-02, 1.726e-03, 2.11e-03, 6.595e-05, -3.257e-04, 4.101e-05),
    9: (0.0, -1.9e-02, -2.978e-02, -2.23e-05, 7.977e-04, 1.059e-03, 4.053e-04, -3.408e-04),
    10: (0.0, -5.611e-02, -1.782e-02, 9.837e-04, 2.856e-03, 2.208e-04, -1.599e-04, 2.123e-05),
    11: (0.0, -8.87e-02, -6.648e-03, 7.392e-03, 1.008e-03, 1.828e-04, 5.633e-05, -7.355e-05),
    12: (0.0, -4.34e-02, 8.197e-03, 1.53e-06, 4.304e-04, 5.629e-05, -1.277e-05, -1.226e-05),
    13: (1.521, -3.148e-02, 3.184e-02, -1.607e-02, 5.257e-03, -1.002e-03, 9.886e-05, -2.277e-06),
    14: (-10.06, -2.125e-02, 1.839e-02, -1.124e-02, 3.647e-03, -5.119e-04, 2.41e-05, 3.378e-07),
    15: (0.5888, 2.643e-02, -1.39e-02, -1.547e-04, 4.01e-04, -1.09e-04, 2.996e-05, -3.164e-06),
    16: (0.0, 1.322e-02, -2.609e-03, -6.865e-04, 1.924e-04, -1.341e-05, 6.665e-10, 2.146e-08),
    17: (9.633, -7.878e-02, 1.805e-02, -2.255e-03, 2.128e-04, -1.505e-05, 6.425e-07, -1.204e-08),
    18: (-4.676, -5.183e-02, 1.45e-02, -2.883e-03, 3.595e-04, -2.626e-05, 1.026e-06, -1.656e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016272B2/example-6")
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
