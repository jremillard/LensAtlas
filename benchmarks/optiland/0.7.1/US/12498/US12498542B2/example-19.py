"""US12498542B2/example-19: wide-angle lens, 13 elements, 15.22 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 15.22 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (139.6006, 10.0, (1.552, 70.7)),  # 1
    (23.5476, 7.1845, None),
    (41.0046, 4.1476, (1.497, 81.61)),
    (13.7327, 12.3541, None),
    (-30.9445, 1.0133, (1.497, 81.61)),  # 5
    (17.3392, 6.5981, (1.51742, 52.43)),
    (-20.4165, 0.4858, None),
    (-16.5031, 1.1435, (1.4971, 81.56)),
    (-122.8217, 2.0056, None),
    (-165.0115, 3.1178, (1.52841, 76.45)),  # 10
    (-18.0269, 1.4476, None),
    (INF, 1.1271, None),  # 12: stop
    (-29.8215, 2.4719, (1.497, 81.61)),
    (-15.4532, 0.427, None),
    (60.8094, 5.2456, (1.4971, 81.56)),  # 15
    (-20.2003, 0.0998, None),
    (-33.3448, 1.0154, (1.60342, 38.01)),
    (149.6263, 0.1042, None),
    (101.4636, 3.9773, (1.497, 81.61)),
    (-20.6514, 1.0031, (1.58144, 40.89)),  # 20
    (-83.7135, 0.1, None),
    (-10355.5657, 1.0127, (1.8061, 40.73)),
    (34.704, 0.7376, None),
    (42.9371, 6.0487, (1.53775, 74.7)),
    (-81.0146, 26.9959, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, -8.8817842e-17, 1.5394326e-04, -9.8495094e-05, 3.7182637e-05, -7.8113486e-06, 1.0026418e-06, -7.2514676e-08, -6.3796721e-10, 8.1311065e-10, -7.4136554e-11, -7.3000752e-14, 4.2667172e-13, -2.0169129e-14, -6.9500091e-16, 7.3825932e-17, -5.7540207e-19, -8.2127499e-20, 1.9035125e-21),
    9: (0.0, 7.8062556e-19, 1.5444263e-04, -1.8002309e-06, 1.0115293e-06, 2.1455976e-07, -4.7246635e-08, -1.1954475e-09, 5.8886385e-10, 3.6279306e-12, -3.8544631e-12, -4.2148137e-15, 1.4757521e-14, -6.1566862e-18, -3.3195866e-17, 2.2791486e-20, 4.0684753e-20, -1.8507241e-23, -2.0985855e-23),
    15: (0.0, 3.469447e-19, -4.2345303e-05, -6.5304808e-06, 9.9065871e-07, 6.1454016e-08, -2.5606067e-08, -9.9702085e-11, 4.0761249e-10, -8.2153505e-12, -3.3274151e-12, 7.9983108e-14, 1.4985079e-14, -3.4170361e-16, -3.779585e-17, 7.1961688e-19, 4.9599459e-20, -6.0958976e-22, -2.5832745e-23),
    16: (0.0, -1.5612511e-18, -1.0984325e-04, -1.2199858e-05, 1.7441433e-06, 3.2445458e-07, -3.9017801e-08, -4.3976865e-09, 6.0167568e-10, 3.2690445e-11, -5.3033277e-12, -1.5711598e-13, 2.7735422e-14, 4.8061907e-16, -8.6564207e-17, -8.4239089e-19, 1.5010551e-19, 6.3952066e-22, -1.1163592e-22),
    22: (0.0, 9.486769e-21, -9.7712303e-05, 4.1635049e-06, 2.2684736e-06, -3.9894861e-08, -2.2760535e-08, 1.4930896e-10, 1.0537538e-10, -1.2703517e-13, -1.1203715e-13, -1.1516849e-15, -9.9120205e-16, 4.657224e-18, 4.5297552e-18, -7.0959669e-21, -7.7191799e-21, 3.9626259e-24, 4.8788834e-24),
    23: (0.0, 0.0, -2.0349166e-05, 1.1571785e-06, 1.817055e-06, 9.4556197e-09, -2.7403856e-08, -2.5270279e-10, 2.0754868e-10, 1.7624732e-12, -9.3206416e-13, -6.3103099e-15, 2.6036621e-15, 1.2466489e-17, -4.4808379e-18, -1.2685821e-20, 4.3893005e-21, 5.0341983e-24, -1.8890327e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-19")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
