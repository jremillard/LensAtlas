"""Miniature camera lens, 6 elements, 1.5 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-4.7796, -0.26996, 3.2046, -333.46, 8755.4, -147690.0, 1519600.0, -9428200.0, 32314000.0, -46853000.0),
    2: (1.6533, -11.287, 10.136, 915.53, -9235.7, -2169.3, 707280.0, -6058000.0, 22890000.0, -34460000.0),
    3: (-15.2614, -5.5181, -63.328, 1185.2, 17564.0, -708880.0, 9643000.0, -69998000.0, 271470000.0, -444160000.0),
    4: (-2.1981, -1.5321, 2.8125, -1324.4, 90840.0, -2447100.0, 35994000.0, -306180000.0, 1423600000.0, -2823400000.0),
    5: (-0.7255, -1.4537, 71.13, -5017.7, 206650.0, -4948600.0, 72022000.0, -633010000.0, 3105600000.0, -6582800000.0),
    6: (9.8317, 0.66478, -43.615, 3003.7, -115600.0, 2716100.0, -39734000.0, 351910000.0, -1725900000.0, 3567900000.0),
    8: (-0.2158, 6.7643, 30.778, 553.25, -70357.0, 2708300.0, -55210000.0, 642030000.0, -3985400000.0, 10228000000.0),
    9: (-13.2647, -25.032, 744.51, -16433.0, 266340.0, -3050200.0, 23751000.0, -118880000.0, 344620000.0, -436280000.0),
    10: (50.658, -17.908, 431.24, -8656.7, 120010.0, -1152500.0, 7537600.0, -33137000.0, 92232000.0, -119390000.0),
    11: (99.0, 0.46093, -67.201, 1139.8, -9826.8, 51622.0, -175210.0, 379790.0, -478070.0, 263730.0),
    12: (-99.0, 2.5744, -85.183, 1149.7, -8842.2, 42637.0, -132210.0, 255780.0, -279900.0, 131780.0),
    13: (37.4004, -1.4686, 0.79561, 10.512, -36.333, -36.504, 511.93, -1443.3, 1804.5, -842.43),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9003, 0.2, 1.55),  # 1
    (0.9003, 0.025, None),
    (0.7029, 0.15, 1.6),
    (0.4602, 0.025, None),
    (0.433, 0.2125, 1.54),  # 5
    (-1.5858, 0.025, None),
    (INF, 0.3123, None),
    (-0.3028, 0.2005, 1.67),
    (-0.4491, 0.025, None),
    (-2.963, 0.2, 1.54),  # 10
    (-12.8535, 0.025, None),
    (19.77, 0.239, 1.56),
    (4.661, 2.0869, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733485B2/table-20")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
