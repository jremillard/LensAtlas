"""US12687702B2/table-5: miniature camera lens, 7 elements, 2.912 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.912 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -12.423, None),  # 1: stop
    (16.714, 0.931, (1.7725, 49.61)),
    (4.737, 2.133, None),
    (43.261, 0.626, (1.5365, 55.98)),
    (4.518, 2.24, None),  # 5
    (-21.439, 4.882, (1.6604, 20.53)),
    (-7.64, 0.848, None),
    (17.852, 1.5, (1.497, 81.59)),
    (-5.106, 0.05, None),
    (13.151, 2.366, (1.5365, 55.98)),  # 10
    (-9.879, 0.0, None),
    (-9.879, 0.928, (1.6604, 20.53)),
    (4.754, 0.788, None),
    (5.404, 1.87, (1.5365, 55.98)),
    (-12.251, 0.7, None),  # 15
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 3.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (83.71, 5.1623e-03, -7.8492e-04, 1.1373e-04, -1.2648e-05, 9.7885e-07, -5.0324e-08, 1.6448e-09, -3.1192e-11, 2.6535e-13),
    5: (0.30844, 6.0247e-03, 2.8136e-04, -6.7233e-04, 3.317e-04, -8.7346e-05, 1.3824e-05, -1.3131e-06, 6.9244e-08, -1.5562e-09),
    6: (35.727, -2.1389e-03, -5.5474e-04, 2.8211e-04, -9.2977e-05, 1.8459e-05, -2.2263e-06, 1.5587e-07, -5.4669e-09, 6.2426e-11),
    7: (-12.814, -4.4949e-03, 3.7908e-04, 3.3815e-05, -3.4717e-05, 1.2534e-05, -2.5458e-06, 3.0077e-07, -1.9261e-08, 5.2431e-10),
    10: (-56.11, -7.5603e-04, 2.9278e-04, -4.306e-04, 2.1951e-04, -6.6536e-05, 1.2883e-05, -1.4905e-06, 8.5665e-08, -1.3862e-09),
    11: (-3.9559, -1.4202e-02, 4.7126e-03, -5.7646e-04, -2.1398e-04, 9.1162e-05, -1.6839e-05, 1.8142e-06, -1.127e-07, 3.0568e-09),
    12: (-3.9559, -1.4202e-02, 4.7126e-03, -5.7646e-04, -2.1398e-04, 9.1162e-05, -1.6839e-05, 1.8142e-06, -1.127e-07, 3.0568e-09),
    13: (-6.9638, -5.0944e-03, 2.0952e-03, -6.0839e-04, 1.054e-04, -1.286e-05, 1.0842e-06, -5.605e-08, 1.3168e-09, 3.3519e-13),
    14: (-3.772, -4.8025e-03, 1.3035e-03, -2.3221e-04, 3.3171e-05, -3.4737e-06, 2.4716e-07, -1.1559e-08, 3.4292e-10, -4.8174e-12),
    15: (-107.26, -6.1399e-03, 1.6799e-03, -2.9271e-04, 4.241e-05, -4.1272e-06, 2.6642e-07, -1.1196e-08, 2.7786e-10, -2.3607e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687702B2/table-5")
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
