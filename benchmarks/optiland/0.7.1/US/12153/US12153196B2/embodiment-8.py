"""US12153196B2/embodiment-8: miniature camera lens, 8 elements, 3.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.55 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.52, None),  # 1: stop
    (1.7781, 0.7253, (1.547, 56.1)),
    (5.9898, 0.1396, None),
    (7.7173, 0.2, (1.668, 20.4)),
    (3.2325, 0.2053, None),  # 5
    (2.135, 0.251, (1.547, 56.1)),
    (2.1631, 0.117, None),
    (2.8871, 0.3264, (1.547, 56.1)),
    (11.2984, 0.0774, None),
    (696.6028, 0.2, (1.658, 21.5)),  # 10
    (33.1875, 0.167, None),
    (4.0225, 0.2836, (1.658, 21.5)),
    (1.5837, 0.0994, None),
    (1.3237, 0.5922, (1.621, 25.9)),
    (4.8055, 0.3321, None),  # 15
    (4.2655, 0.3625, (1.537, 55.7)),
    (1.5441, 0.1671, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.6844, 4.251e-02, -5.7745e-02, 1.8871e-01, -3.8897e-01, 4.8466e-01, -3.7536e-01, 1.7585e-01, -4.6121e-02, 5.2039e-03),
    3: (-24.5955, 1.5071e-02, -2.9417e-03, -1.7359e-01, 3.1504e-01, -2.8871e-01, 1.5156e-01, -4.3784e-02, 5.5705e-03, -7.5709e-05),
    4: (-11.1064, -6.5403e-03, 1.0941e-01, -5.9686e-01, 1.1578e+00, -1.212e+00, 7.6226e-01, -2.8545e-01, 5.882e-02, -5.2074e-03),
    5: (4.967, -6.3008e-02, 1.1413e-01, -3.5522e-01, 2.805e-01, 5.5617e-01, -1.4389e+00, 1.3423e+00, -5.8686e-01, 1.0035e-01),
    6: (-57.6114, 3.694e-01, -1.6145e+00, 4.5257e+00, -9.222e+00, 1.2618e+01, -1.1174e+01, 6.1213e+00, -1.8593e+00, 2.3502e-01),
    7: (-11.8457, -2.2481e-01, 9.6424e-01, -3.2856e+00, 7.1398e+00, -1.0881e+01, 1.1312e+01, -7.475e+00, 2.8149e+00, -4.5851e-01),
    8: (-0.4714, -2.1702e-01, 4.2119e-01, -6.3988e-01, 1.104e+00, -2.7946e+00, 4.6078e+00, -4.1593e+00, 1.9386e+00, -3.6553e-01),
    9: (73.6427, -3.2982e-01, 6.0934e-01, 5.4608e-01, -4.4948e+00, 8.9881e+00, 9.7886e+00, 6.2706e+00, -2.2252e+00, 3.4107e-01),
    10: (99.0, -1.986e-01, 8.7962e-01, -1.2817e+00, 3.2174e-01, 1.3167e+00, -1.8202e+00, 1.0369e+00, -2.6532e-01, 2.1825e-02),
    11: (-99.0, -5.2445e-02, 6.83e-01, -1.7962e+00, 2.5228e+00, -2.2307e+00, 1.2927e+00, -4.8631e-01, 1.0799e-01, -1.0546e-02),
    12: (-5.1026, -4.3301e-01, 1.668e+00, -4.4176e+00, 7.9384e+00, -9.6571e+00, 7.672e+00, -3.7854e+00, 1.0457e+00, -1.2257e-01),
    13: (-39.4748, -1.47e-01, 2.6408e-02, 1.8695e-01, -3.7662e-01, 3.3296e-01, -1.7246e-01, 5.304e-02, -7.6123e-03, 1.7766e-04),
    14: (-20.209, 1.9325e-01, -6.318e-01, 8.4814e-01, -7.0598e-01, 2.7257e-01, -1.1037e-02, -1.8906e-02, 2.8943e-03, 2.1504e-04),
    15: (-30.1664, 7.1202e-02, -7.136e-02, 1.8468e-02, -4.848e-03, 7.6779e-03, -5.4662e-03, 1.7697e-03, -2.7493e-04, 1.6777e-05),
    16: (1.6227, -4.178e-01, 2.7821e-01, -6.3281e-02, -6.1336e-03, 2.797e-03, 1.2018e-03, -6.0214e-04, 9.0769e-05, -4.7501e-06),
    17: (-7.6013, -1.9815e-01, 1.1914e-01, -4.6476e-02, 1.1972e-02, -2.2646e-03, 3.5675e-04, -4.4036e-05, 3.3257e-06, -1.064e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12153196B2/embodiment-8")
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
