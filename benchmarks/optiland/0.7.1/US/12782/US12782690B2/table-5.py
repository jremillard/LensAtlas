"""US12782690B2/table-5: miniature camera lens, 7 elements, 1.746 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.746 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.161, None),  # 1: stop
    (8.225, 0.713, (1.8707, 40.73)),
    (2.758, 0.743, None),
    (0.98, 0.47, (1.5346, 55.69)),
    (0.655, 0.932, None),  # 5
    (3.97, 0.812, (1.6613, 20.37)),
    (7.729, 0.694, None),
    (-18.009, 1.682, (1.5928, 68.35)),
    (-1.981, 0.05, None),
    (3.981, 1.893, (1.5444, 55.82)),  # 10
    (-4.628, 0.03, None),
    (-4.762, 0.617, (1.661, 20.53)),
    (2.885, 0.284, None),
    (1.764, 1.393, (1.5444, 55.82)),
    (-76.588, 0.356, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.483, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    4: (-0.89485, -4.7254e-02, 8.9436e-03, -8.278e-02, 7.0829e-02, -3.3328e-02, 1.1412e-02, -3.096e-03, 6.3966e-04, -9.1478e-05, 7.9267e-06, -2.9918e-07, -5.7467e-09, 6.2845e-10, -3.6839e-14),
    5: (-4.4956, 1.5029e+00, -4.5326e+00, 1.2392e+01, -2.7171e+01, 4.4493e+01, -5.3657e+01, 4.7652e+01, -3.1149e+01, 1.4888e+01, -5.116e+00, 1.2239e+00, -1.9207e-01, 1.7591e-02, -7.0092e-04),
    6: (4.8705, 3.1389e-02, 3.0861e-01, -1.7889e+00, 7.1284e+00, -1.9368e+01, 3.7201e+01, -5.1528e+01, 5.1914e+01, -3.7998e+01, 1.996e+01, -7.3191e+00, 1.776e+00, -2.5587e-01, 1.6545e-02),
    7: (40.948, 8.2469e-02, -9.4967e-02, 5.3154e-01, -7.9757e-01, -2.0362e+00, 1.2643e+01, -2.8318e+01, 3.538e+01, -2.5905e+01, 1.0403e+01, -1.772e+00, 8.3207e-06, 7.9064e-05, 1.4473e-04),
    10: (-3.0507, 5.5889e-03, -5.1501e-03, 4.4303e-03, -2.4707e-03, 7.7978e-04, -9.1535e-05, -1.7268e-05, 6.0592e-06, -4.8462e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-90.465, -1.8348e-01, 1.1623e-02, 1.2178e-01, -1.087e-01, 4.679e-02, -1.1543e-02, 1.6396e-03, -1.2204e-04, 3.5484e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-67.023, -2.045e-01, 6.3613e-02, 7.5844e-02, -8.5394e-02, 3.9655e-02, -1.0342e-02, 1.5659e-03, -1.2738e-04, 4.249e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-25.068, -8.0807e-02, 9.3484e-02, -6.375e-02, 3.0852e-02, -1.0355e-02, 2.2914e-03, -3.1575e-04, 2.4464e-05, -8.125e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-6.0976, -3.5269e-03, 1.3248e-02, -1.0018e-02, 4.1406e-03, -1.0779e-03, 1.8744e-04, -2.1502e-05, 1.451e-06, -4.2544e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-381.91, 3.0412e-02, -1.0927e-02, 7.3455e-03, -4.7957e-03, 1.7248e-03, -3.4262e-04, 3.7944e-05, -2.1991e-06, 5.2027e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782690B2/table-5")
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
