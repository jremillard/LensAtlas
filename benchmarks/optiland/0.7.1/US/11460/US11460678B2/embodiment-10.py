"""US11460678B2/embodiment-10: wide-angle lens, 7 elements, 1.95 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.95 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-13.357, 0.502, (1.545, 56.1)),  # 1
    (1.573, 0.751, None),
    (3.007, 0.98, (1.639, 23.5)),
    (5.132, 0.212, None),
    (INF, -0.072, None),  # 5: stop
    (2.413, 0.521, (1.545, 56.1)),
    (-5.808, -0.027, None),
    (INF, 0.146, None),
    (4.337, 0.595, (1.544, 56)),
    (-3.063, 0.151, None),  # 10
    (-1.058, 0.36, (1.639, 23.5)),
    (-4.668, -0.055, None),
    (INF, 0.128, None),
    (1.351, 0.92, (1.544, 56)),
    (13.315, 0.295, None),  # 15
    (1.404, 0.486, (1.587, 28.3)),
    (1.123, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 8.6789e-02, -4.7182e-02, 1.7209e-02, -4.0863e-03, 6.0008e-04, -4.9199e-05, 1.7291e-06, 0.0, 0.0),
    2: (-1.0078, 1.2344e-01, 5.3611e-02, -1.3888e-01, 1.1071e-01, -2.9651e-02, -4.4898e-04, 0.0, 0.0, 0.0),
    3: (-33.868, 1.1229e-01, -1.6928e-01, 1.5624e-01, -7.6681e-02, 7.506e-03, 2.5175e-03, 0.0, 0.0, 0.0),
    4: (-63.865, 1.8989e-02, 3.0338e-01, -1.5786e+00, 5.4718e+00, -9.0729e+00, 5.9381e+00, 0.0, 0.0, 0.0),
    6: (-1.1595, -6.5753e-02, 1.3657e-01, -8.679e-02, -1.5796e-01, 3.8718e-01, 0.0, 0.0, 0.0, 0.0),
    7: (-9.8026, -4.6961e-01, 8.1527e-01, -1.8575e+00, 3.7708e+00, -4.7207e+00, 2.7281e+00, 0.0, 0.0, 0.0),
    9: (-10.833, -4.2395e-01, 5.2576e-01, -1.4089e+00, 4.4567e+00, -7.9907e+00, 6.7641e+00, -2.0086e+00, 0.0, 0.0),
    10: (-1.5935, 7.4539e-02, -1.4802e+00, 3.9705e+00, -6.8477e+00, 6.8145e+00, -3.7108e+00, 9.5255e-01, 0.0, 0.0),
    11: (-0.77563, 6.4054e-01, -2.7269e+00, 6.7918e+00, -9.7397e+00, 6.386e+00, -7.3278e-01, -5.9577e-01, 0.0, 0.0),
    12: (-97.609, -1.0363e-01, -4.6676e-01, 1.9445e+00, -3.0797e+00, 2.6491e+00, -1.2944e+00, 3.4026e-01, -3.7887e-02, 0.0),
    14: (-0.66149, -4.1965e-01, 4.1025e-01, -3.1892e-01, 1.6674e-01, -4.7234e-02, -3.2811e-03, 7.5959e-03, -2.2815e-03, 2.2692e-04),
    15: (-99.0, -7.0939e-02, 3.0786e-02, -7.2612e-02, 1.1281e-01, -7.9905e-02, 3.0152e-02, -6.3483e-03, 7.0394e-04, -3.1962e-05),
    16: (-0.97608, -3.8196e-01, 1.3254e-01, -8.5337e-02, 7.9607e-02, -4.0244e-02, 1.0356e-02, -1.3148e-03, 6.6913e-05, -2.5927e-07),
    17: (-1.0797, -3.6303e-01, 2.0664e-01, -9.1786e-02, 3.1152e-02, -7.7429e-03, 1.3328e-03, -1.4895e-04, 9.7056e-06, -2.8002e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-10")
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
