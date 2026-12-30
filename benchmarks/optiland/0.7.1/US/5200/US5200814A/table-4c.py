"""Projection lens for a television tube, 82.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-16.189407, 1.1498669e-06, -2.4753948e-09, 8.1308045e-13, -8.0043502e-17),
    2: (5.1602704, -8.7814749e-07, -8.8572238e-10, 4.2383561e-13, -6.9523697e-17),
    3: (32.446014, 1.2892306e-06, 5.4255156e-10, -1.2512788e-13, -4.4846432e-18),
    4: (-0.97792351, 5.5951091e-07, -8.8977145e-11, 1.400104e-13, -3.7519788e-17),
    8: (-8.4842262, 1.3331337e-06, -2.5093905e-10, 1.1400195e-12, -6.9844876e-16),
    9: (-12.595605, 2.220997e-06, 1.4163943e-11, 1.2598403e-12, -6.8300968e-16),
    10: (0.43685383, -2.2490422e-06, 2.1655113e-09, -1.6291118e-12, 6.570964e-16),
    13: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (90.546, 8.874, 1.5889),  # 1
    (132.65, 18.864, None),
    (-404.37, 9.5, 1.49334),
    (-119.97, 0.5, None),
    (80.34, 26.5, 1.6228),  # 5
    (-75.0, 2.0, 1.62399),
    (INF, 12.631, None),
    (413.98, 7.2957, 1.49334),
    (-301.02, 27.771, None),
    (-52.122, 3.3421, 1.49334),  # 10
    (-50.132, 12.0, 1.44464),
    (INF, 13.4, 1.53983),
    (-341.28, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200814A/table-4c")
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
