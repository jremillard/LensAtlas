"""Miniature camera lens, 6 elements, 4.76 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.578042, -0.00504888, -0.0495792, 0.12044, -0.2359106, 0.2749849, -0.1983443, 0.0878535, -0.02164841, 0.002249496),
    3: (-19.68015, -0.04851684, -0.02178744, 0.1213445, -0.2416859, 0.302403, -0.2357433, 0.1114619, -0.02897194, 0.003151803),
    4: (2.827835, -0.04497292, 0.06220331, -0.05470239, 0.07706774, -0.05987169, 0.01569438, 0.005382041, -0.004128048, 0.0006930637),
    5: (0.0, -0.1110752, 0.3464784, -0.8951157, 1.370799, -1.32469, 0.8190226, -0.3128946, 0.06698071, -0.006126349),
    6: (0.0, -0.07341816, 0.3670389, -1.010824, 1.637073, -1.713845, 1.187773, -0.5207202, 0.1297957, -0.01395882),
    7: (2.280547, -0.01052718, 0.03765614, 0.1329634, -0.7108769, 1.447525, -1.609771, 1.033108, -0.3582093, 0.05206324),
    8: (-4.684959, -0.08411389, -0.006588636, 0.07047183, -0.1421988, 0.137005, -0.07078239, 0.01550075, 0.0, 0.0),
    9: (-0.2530434, -0.07882449, 0.002985282, -0.008684272, 0.001181031, 0.004368255, -0.00550609, 0.002033324, 0.0, 0.0),
    10: (-0.4006618, 0.03913418, -0.03598701, -0.001910302, 0.01561088, -0.01027008, 0.001980846, 0.0, 0.0, 0.0),
    11: (-5.405155, 0.1092597, -0.2192776, 0.1831254, -0.08347364, 0.02263454, -0.003564884, 0.0002532212, 0.0, 0.0),
    12: (0.0, 0.1920929, -0.3216343, 0.2187639, -0.09116332, 0.02217519, -0.002793763, 0.0001398958, 0.0, 0.0),
    13: (0.0, 0.1269719, -0.1941981, 0.1109825, -0.03711419, 0.007253192, -0.0007507837, 3.165895e-05, 0.0, 0.0),
    14: (4.224556, -0.2600616, 0.1221803, -0.03143571, 0.005036676, -0.0005009306, 2.83372e-05, -6.988483e-07, 0.0, 0.0),
    15: (-8.836801, -0.124591, 0.06024715, -0.01714897, 0.002981166, -0.0003145799, 1.829812e-05, -4.436602e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.2611, None),  # 1
    (2.4, 0.516, 1.544),
    (20.9819, 0.1653, None),
    (10.0, 0.5684, 1.535),
    (-45.9191, 0.03, None),  # 5
    (15.5211, 0.25, 1.671),
    (3.8649, 0.3241, None),
    (3.8762, 0.3024, 1.671),
    (4.7281, 0.5248, None),
    (-5.89, 0.4027, 1.535),  # 10
    (-2.2765, 0.1964, None),
    (INF, 0.4407, 1.661),
    (INF, 0.237, None),
    (7.0902, 0.48, 1.535),
    (1.6087, 0.4, None),  # 15
    (INF, 0.21, 1.517),
    (INF, 0.5587, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11307386B2/example-10")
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
