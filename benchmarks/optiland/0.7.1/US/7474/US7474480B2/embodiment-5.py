"""Miniature camera lens, 4 elements, 2.06 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.08749, -0.04326, 0.0),
    4: (0.0, -0.03189, -0.50788, -0.32828),
    5: (0.0, -0.40412, 1.00041, -1.40748),
    8: (0.0, -0.24978, 0.479152, -0.37304),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.3486, 0.1344, 1.5901),  # 1
    (INF, 0.5, 1.474),
    (INF, 0.1226, 1.5901),
    (-5.0676, 0.799, None),
    (2.1051, 0.13, 1.5901),  # 5
    (INF, 0.5, 1.474),
    (INF, 0.12, 1.4431),
    (4.2187, 0.7, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474480B2/embodiment-5")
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
