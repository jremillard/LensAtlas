"""US11531191B2/embodiment-7: wide-angle lens, 8 elements, 6.93 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 2000.0
STOP = 1
EPD = 6.93 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.51, None),  # 1: stop
    (3.016, 0.618, (1.545, 56.1)),
    (5.348, 0.362, None),
    (7.183, 0.335, (1.669, 19.5)),
    (4.754, 0.371, None),  # 5
    (INF, -0.315, None),
    (6.657, 0.711, (1.544, 56)),
    (-30.026, 0.6, None),
    (-92.547, 0.362, (1.669, 19.5)),
    (-253.165, 0.511, None),  # 10
    (-4.054, 0.452, (1.614, 26)),
    (-7.287, 0.13, None),
    (3.1, 0.602, (1.566, 37.4)),
    (4.245, 0.891, None),
    (4.683, 0.74, (1.562, 44.6)),  # 15
    (-194.553, 0.572, None),
    (-332.226, 0.6, (1.566, 37.4)),
    (2.817, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.265, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.48311, -2.1264e-03, -8.9466e-04, 7.866e-05, -6.9728e-05, -2.3746e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-3.2906, 4.0878e-04, -1.2798e-04, -5.5959e-04, 2.8039e-04, -1.8765e-04, 3.2504e-05, 0.0, 0.0, 0.0),
    4: (-0.65001, -1.9779e-02, 1.271e-03, 6.6653e-04, 4.5605e-04, -5.7337e-04, 2.0304e-04, -2.2498e-05, 0.0, 0.0),
    5: (-12.49, -2.1316e-03, -3.7746e-03, -4.4191e-03, 6.5554e-03, -3.2835e-03, 7.9226e-04, -7.4538e-05, 0.0, 0.0),
    7: (0.67863, 5.9391e-03, -7.3346e-04, -8.6569e-03, 8.2553e-03, -3.4161e-03, 7.0011e-04, -5.6393e-05, 0.0, 0.0),
    8: (-47.577, 2.3008e-03, -4.3691e-03, 5.2646e-03, -3.8563e-03, 1.6293e-03, -3.6856e-04, 3.478e-05, 0.0, 0.0),
    9: (99.0, -1.14e-02, -9.1639e-03, 3.2456e-03, -2.0107e-03, 7.6164e-04, -1.5575e-04, 1.3432e-05, 0.0, 0.0),
    10: (99.0, 3.832e-03, -1.4093e-02, 8.1402e-03, -4.1935e-03, 1.4088e-03, -2.8182e-04, 3.0759e-05, -1.3669e-06, 0.0),
    11: (-0.22045, 5.2005e-02, -3.7673e-02, 1.9633e-02, -6.7983e-03, 1.5183e-03, -2.0895e-04, 1.6158e-05, -5.4277e-07, 0.0),
    12: (0.052687, 1.6428e-02, -1.9743e-02, 8.1897e-03, -2.0981e-03, 3.5894e-04, -3.7494e-05, 2.0918e-06, -4.7179e-08, 0.0),
    13: (-12.333, 9.4881e-03, -2.4012e-03, 3.7913e-04, -1.4583e-04, 3.143e-05, -3.6068e-06, 2.2808e-07, -7.4627e-09, 9.8344e-11),
    14: (-4.2621, -2.276e-02, 1.2852e-02, -3.8848e-03, 6.5937e-04, -6.9967e-05, 4.698e-06, -1.9208e-07, 4.3337e-09, -4.1164e-11),
    15: (-1.0001, 1.2034e-03, -4.5709e-03, 8.1874e-04, -1.5178e-04, 1.964e-05, -1.4295e-06, 5.7328e-08, -1.193e-09, 1.0089e-11),
    16: (-99.0, 2.7784e-02, -7.9801e-03, 8.7054e-04, -4.6621e-05, 9.6463e-07, 2.0331e-08, -1.5332e-09, 2.9697e-11, -1.8557e-13),
    17: (-99.0, -3.5084e-02, 6.7993e-03, -6.482e-04, 3.483e-05, -1.0925e-06, 1.9669e-08, -1.9509e-10, 1.191e-12, -6.6992e-15),
    18: (-6.9417, -2.2514e-02, 4.0481e-03, -4.3439e-04, 2.924e-05, -1.2807e-06, 3.6356e-08, -6.4368e-10, 6.4618e-12, -2.8139e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11531191B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
