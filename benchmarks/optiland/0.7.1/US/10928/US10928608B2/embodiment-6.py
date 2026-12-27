"""US10928608B2/embodiment-6: wide-angle lens, 6 elements, 3.76 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.76 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-37.025, 0.243, (1.582, 30.2)),  # 1
    (-11.084, -0.028, None),
    (INF, 0.191, None),  # 3: stop
    (-17.653, 0.53, (1.53, 58)),
    (-1.98, -0.206, None),  # 5
    (INF, 0.25, None),
    (4.19, 0.262, (1.688, 18.7)),
    (2.357, 0.435, None),
    (15.045, 0.377, (1.54, 48)),
    (7.04, 0.762, None),  # 10
    (-6.201, 0.918, (1.53, 58)),
    (-1.015, 0.168, None),
    (4.496, 0.675, (1.582, 30.2)),
    (0.961, 1.0, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.279, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (90.0, -7.8137e-02, -1.216e-03, 1.3903e-02, -2.9014e-03, 1.5779e-02, -5.6984e-03, 0.0, 0.0, 0.0),
    2: (68.814, -7.2673e-02, 2.8661e-02, -4.2534e-02, 1.8836e-01, -2.2897e-01, 1.2774e-01, 0.0, 0.0, 0.0),
    4: (-42.325, -3.6108e-02, -3.7032e-02, -3.0545e-03, 6.2475e-02, -1.1474e-01, 6.6291e-02, 0.0, 0.0, 0.0),
    5: (-0.37272, 2.4122e-02, -2.0973e-01, 2.8469e-01, -2.7458e-01, 1.3875e-01, -3.2949e-02, 0.0, 0.0, 0.0),
    7: (-12.976, -6.3576e-02, -3.0361e-02, -1.0263e-02, 9.1254e-02, -1.185e-01, 6.9385e-02, -1.59e-02, 0.0, 0.0),
    8: (-20.242, 3.1911e-02, -9.9103e-02, 6.5558e-02, -7.2612e-03, -2.2091e-02, 1.6159e-02, -3.6275e-03, 0.0, 0.0),
    9: (70.984, -1.4911e-01, 9.8229e-02, -1.0332e-01, 8.9976e-02, -5.4954e-02, 2.1675e-02, -3.7365e-03, 0.0, 0.0),
    10: (-90.0, -1.0211e-01, 4.9324e-02, -4.9308e-02, 3.2828e-02, -1.5727e-02, 4.6385e-03, -5.8859e-04, 0.0, 0.0),
    11: (8.9557, -1.2788e-02, 2.0999e-02, -2.1671e-02, 1.4287e-02, -5.9853e-03, 1.0692e-03, 8.3038e-05, -6.6335e-05, 8.6379e-06),
    12: (-3.7523, -1.0733e-01, 1.0367e-01, -8.91e-02, 5.9098e-02, -2.8064e-02, 9.5224e-03, -2.2501e-03, 3.2779e-04, -2.1286e-05),
    13: (0.76525, -4.9739e-02, 1.0242e-02, -4.9441e-03, 2.6598e-03, -1.003e-03, 2.3726e-04, -3.3859e-05, 2.6627e-06, -8.8196e-08),
    14: (-4.3522, -2.6608e-02, 5.9924e-03, -1.2253e-03, 1.9888e-04, -2.5598e-05, 2.4587e-06, -1.6118e-07, 6.2789e-09, -1.0816e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-6")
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
