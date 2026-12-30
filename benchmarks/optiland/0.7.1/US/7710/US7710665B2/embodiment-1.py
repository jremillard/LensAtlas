"""Miniature camera lens, 5 elements, 5.686 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.69117234, -0.00018853279, -0.0012652153, 0.0015392294, -0.0027466579, 0.0, 0.0),
    2: (5.0546153, 0.0039975578, -0.0064048439, 0.0048814698, -0.0038993474, 0.0, 0.0),
    6: (-30.965193, -0.00097251149, -0.018413714, -0.0024845336, 0.0029357524, -0.00073399888, 0.0),
    7: (-7.957998, -0.072312563, 0.024649754, -0.010068218, 0.0016019546, 9.6125115e-05, 0.0),
    8: (-111.15667, -0.077440323, 0.0098133269, 0.005582738, -0.0020210129, 0.00025215715, -1.1173052e-05),
    9: (-8.2783309, -0.050290519, 0.01228215, -0.0019267219, 0.00015793272, -5.9134683e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.649, 0.7, 1.583),  # 1
    (-7.776, 0.06, None),
    (-14.607, 0.65, 1.697),
    (-4.577, 0.35, 1.62),
    (3.964, 1.3, None),  # 5
    (-11.714, 0.75, 1.53),
    (-1.731, 0.45, None),
    (-4.628, 0.7, 1.53),
    (2.775, 0.6, None),
    (INF, 0.145, 1.5168),  # 10
    (INF, 0.82, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7710665B2/embodiment-1")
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
