"""US9523841B1/embodiment-8: miniature camera lens, 8 elements, 5.25 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.25 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.266, None),  # 1: stop
    (2.159, 0.471, (1.53, 55.8)),
    (2.576, 0.05, None),
    (2.321, 0.514, (1.544, 55.9)),
    (-29.52, 0.05, None),  # 5
    (22.394, 0.35, (1.639, 23.5)),
    (3.182, 0.454, None),
    (-101.913, 0.447, (1.544, 55.9)),
    (214.965, 0.05, None),
    (-27.597, 0.619, (1.53, 55.8)),  # 10
    (12.909, 0.232, None),
    (5.853, 0.5, (1.544, 55.9)),
    (-3.289, 0.09, None),
    (-31.04, 0.5, (1.639, 23.5)),
    (24.401, 0.573, None),  # 15
    (11.477, 0.5, (1.544, 55.9)),
    (1.928, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1173, 8.8316e-03, 7.5525e-03, -1.7848e-02, 2.2627e-02, -1.902e-02, 7.1247e-03, -1.2481e-03),
    3: (-10.47, -3.7944e-02, -5.2898e-03, 1.2647e-02, -1.6575e-03, -2.5743e-03, -4.3887e-04, 4.3328e-04),
    4: (-0.057611, -1.1235e-01, 2.5228e-02, 8.7572e-03, -2.9187e-03, 6.5557e-03, -1.7328e-03, 1.6191e-11),
    5: (-1.0, -2.4382e-02, 3.3087e-02, -3.3511e-02, 2.548e-02, -4.2522e-03, 1.1001e-03, 5.9252e-12),
    6: (-12.723, -2.1778e-02, 4.2418e-02, -5.0955e-02, 1.7727e-02, 5.6386e-03, -4.2319e-03, 1.8163e-11),
    7: (0.0063789, -3.3394e-03, 2.2913e-02, -3.1831e-02, 2.2662e-02, -6.9149e-03, 1.0005e-03, -1.2321e-04),
    8: (-50.0, -3.9124e-02, -8.548e-03, -1.0463e-03, -1.3878e-03, 4.1908e-03, 2.1728e-03, -1.2555e-03),
    9: (-50.0, -6.9947e-02, 8.986e-03, 3.1519e-04, -2.7922e-03, 5.9093e-03, -2.2588e-03, 2.4227e-04),
    10: (-50.0, -8.3134e-02, 3.8732e-02, 2.5736e-03, 1.5077e-04, -4.0007e-03, 1.883e-03, -2.7172e-04),
    11: (-20.0, -8.4335e-02, -1.0543e-02, 1.4706e-02, 7.672e-03, -9.2211e-03, 2.8096e-03, -2.7966e-04),
    12: (7.2815, 5.8262e-03, -1.9725e-02, -2.1269e-02, 1.6122e-02, -4.1165e-03, 2.8339e-04, 2.0457e-05),
    13: (-24.075, 7.4309e-02, -3.0823e-02, -2.17e-02, 1.8585e-02, -5.2679e-03, 6.7829e-04, -3.3852e-05),
    14: (-19.743, 9.2727e-02, -1.371e-01, 7.6565e-02, -2.2225e-02, 3.5526e-03, -2.9506e-04, 9.734e-06),
    15: (3.0, 2.8093e-02, -6.6422e-02, 3.5331e-02, -9.2579e-03, 1.3274e-03, -1.0007e-04, 3.1062e-06),
    16: (-20.0, -1.163e-01, 1.5153e-02, 3.6199e-03, -1.2015e-03, 1.3732e-04, -7.3293e-06, 1.5341e-07),
    17: (-6.0395, -7.6739e-02, 2.2143e-02, -3.997e-03, 4.4334e-04, -3.0376e-05, 1.2345e-06, -2.3431e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9523841B1/embodiment-8")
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
