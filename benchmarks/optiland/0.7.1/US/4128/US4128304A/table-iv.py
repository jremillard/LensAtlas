"""Abbe microscope condenser of two cemented pairs, 10.5 mm, one aspheric surface. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.536389, 3.80331e-06, -4.28527e-08, 1.24135e-09, -7.09653e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.04, None),  # 1
    (12.727, 10.826, 1.523),
    (-15.135, 2.0, 1.786),
    (-35.151, 0.1, None),
    (8.107, 4.477, 1.62),  # 5
    (INF, 5.473, 1.786),
    (INF, 0.4, None),
    (INF, 1.25, 1.5244),
    (INF, 0.0003606127, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4128304A/table-iv")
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
