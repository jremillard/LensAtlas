"""Miniature camera lens, 5 elements, 2.21 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-52.9162, 0.26002, -0.26004, 0.34196, -0.40057, 0.37133, -0.24584, 0.10653, -0.026821, 0.0029386),
    2: (-36.9066, 0.37089, -0.33734, 0.8225, -1.9374, 3.8619, -5.1504, 4.2215, -1.8539, 0.31601),
    4: (-60.4636, 0.041879, -0.34083, 2.498, -29.064, 196.33, -796.94, 1895.8, -2452.4, 1319.6),
    5: (2.287, -0.16602, -0.16797, 0.91586, -2.7011, -1.0961, 26.277, -70.188, 80.142, -35.522),
    6: (-99.0, -0.25978, -0.186, -0.064436, 3.4619, -14.607, 32.167, -39.495, 25.027, -6.2936),
    7: (-99.0, -0.039646, -0.5627, 1.9217, -3.9966, 5.5619, -4.8456, 2.3939, -0.5628, 0.037549),
    8: (-7.6897, 0.19233, -0.68453, 1.6705, -2.5444, 2.5269, -1.6376, 0.66191, -0.14961, 0.014196),
    9: (-0.9708, 0.18141, -0.32465, 0.55882, -0.68116, 0.59805, -0.35764, 0.13311, -0.02642, 0.0019649),
    10: (-2.9867, -0.29123, 0.046572, 0.16437, -0.25686, 0.18973, -0.082879, 0.020687, -0.0022236, -7.0476e-06),
    11: (-3.2862, -0.19733, 0.1651, -0.10732, 0.050308, -0.016711, 0.0038166, -0.00056857, 4.9697e-05, -1.9326e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.184, 0.3289, 1.55),  # 1
    (9.2863, 0.8611, None),
    (INF, 0.0794, None),
    (4.2238, 0.6103, 1.55),
    (-2.298, 0.2601, None),  # 5
    (197.5863, 0.2684, 1.67),
    (-99.0, 0.3064, None),
    (-2.3501, 0.9086, 1.55),
    (-0.9209, 0.028, None),
    (1.6228, 0.5293, 1.67),  # 10
    (0.7388, 0.7112, None),
    (INF, 0.21, 1.52),
    (INF, 0.3594, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12078784B2/example-4")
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
