"""US10914921B2/embodiment-2: miniature camera lens, 6 elements, 4.174 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.174 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (2.029, 0.514, (1.5449, 55.93)),
    (62.172, 0.037, None),
    (5.24, 0.23, (1.6713, 19.24)),
    (3.079, 0.36, None),  # 5
    (-7.143, 0.23, (1.6713, 19.24)),
    (-18.194, 0.138, None),
    (14.367, 0.549, (1.5352, 56.09)),
    (20.081, 0.473, None),
    (6.575, 0.747, (1.5352, 56.09)),  # 10
    (-1.919, 0.827, None),
    (-1.757, 0.265, (1.713, 53.87)),
    (7.574, 0.12, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.012006, -3.497e-03, 5.1692e-03, -2.7985e-02, 9.8246e-03, 7.2165e-03, -1.1712e-02, 0.0),
    3: (0.0, 8.0358e-03, -3.4278e-02, 4.6602e-04, 2.1293e-03, -4.6736e-04, -6.4873e-03, 1.5516e-03),
    4: (1.2638, -8.8117e-03, -2.0404e-02, 9.8613e-03, 7.5423e-03, -1.7573e-03, -1.5888e-03, 8.1622e-04),
    5: (-0.47891, -2.9926e-02, -8.1017e-03, -1.0504e-02, -3.5001e-03, 1.4912e-03, 2.1957e-03, -5.2858e-03),
    6: (11.409, -1.7915e-02, -2.5874e-02, -1.2351e-02, -6.3838e-03, -4.6008e-03, -1.2412e-03, 2.1827e-03),
    7: (46.805, -9.3181e-03, 1.4818e-02, 8.1113e-03, 5.8236e-04, 1.8236e-04, -7.7614e-05, -2.6547e-05),
    8: (-211.98, -9.7002e-02, 3.9536e-02, -2.4091e-03, 4.7644e-05, 1.2045e-03, -9.1181e-05, -3.0584e-04),
    9: (-331.59, -1.062e-01, 9.7779e-03, -4.3593e-03, 1.1878e-03, -7.0723e-04, 2.5565e-05, 1.8426e-04),
    10: (-18.502, -2.5244e-02, 4.1492e-03, -3.2976e-03, 1.9078e-04, -9.6814e-06, 5.7537e-06, 1.1619e-06),
    11: (-0.47907, 4.8796e-02, 2.2871e-03, -1.733e-03, 2.1211e-04, 2.3216e-05, -6.5303e-06, 3.9098e-07),
    12: (-4.8461, -3.5841e-02, 6.7676e-03, 1.3398e-04, -6.147e-05, -4.4054e-06, 8.1618e-07, -2.0671e-08),
    13: (4.3821, -3.2287e-02, 3.7379e-03, -2.7684e-04, 2.7675e-06, -3.9083e-06, 8.5122e-07, -4.5867e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10914921B2/embodiment-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
