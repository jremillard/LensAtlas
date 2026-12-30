"""Miniature camera lens, 2 elements, 4.99 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00232317, 1.82161e-06, 4.97254e-10, 7.96357e-13),
    2: (0.0, 0.00209554, 3.89617e-07, 4.12586e-10, 9.19888e-13),
    3: (0.0, 0.00325905, 6.74213e-07, 9.50477e-10, 1.72798e-12),
    4: (0.0, 0.00457564, 5.35787e-07, 1.02537e-09, 1.86086e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.2, 3.0, 1.6998),  # 1
    (-3.556, 0.1, None),
    (4.146, 2.2, 1.51825),
    (20.0, 1.0, None),
    (INF, 0.8, 1.51825),  # 5
    (INF, 3.750558, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6011660A/table-3")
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
