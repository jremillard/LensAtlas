"""Projection television lens fully corrected for color, 6 lenses, f = 99 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.3258, -4.2555e-07, -4.9543e-10, 2.648e-13, -2.0345e-16, 6.1635e-20, -1.2486e-23),
    2: (0.0, -5.2887e-07, -2.3905e-10, 6.0365e-14, 6.6225e-17, -5.4544e-20, 1.1586e-23),
    4: (0.0, -2.2688e-08, 1.8679e-11, -5.2303e-14, -2.0711e-17, 9.08e-21, -1.5468e-24),
    7: (0.0, -2.0618e-07, 7.8774e-10, -4.2344e-13, 1.1201e-16, -2.4723e-20, 3.9342e-24),
    8: (0.0, 7.7243e-07, 6.852e-10, -2.1054e-14, -1.5621e-16, 5.4388e-20, -7.0704e-24),
    9: (0.0, -1.9224e-06, 1.0054e-10, -5.1595e-14, 7.0329e-17, 5.1214e-20, -4.2912e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (79.7613, 20.0, 1.49354),  # 1
    (-669.9136, 4.6902, None),
    (-116.8472, 7.0, 1.59495),
    (1056.402, 23.6442, None),
    (70.9138, 28.0, 1.64128),  # 5
    (-124.5127, 0.5, None),
    (-105.1656, 8.23, 1.59495),
    (-269.9804, 55.3717, None),
    (-59.4288, 5.75, 1.49354),
    (-58.0, 8.0, 1.429),  # 10
    (INF, 5.75, 1.537),
    (INF, -0.0002, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4963007A/table-1")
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
