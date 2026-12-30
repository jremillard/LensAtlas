"""Miniature camera lens, 3 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.303, 0.388451, -0.370357, -3.97592),
    5: (0.0, 0.24781, -0.175185, -2.72788),
    6: (0.0, 0.0541975, -0.0321763, -0.00995886),
    7: (0.0, 0.021797, -0.0162655, -0.014736),
    8: (0.0, 0.109898, 0.0333263, -0.00323571),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-253.835, 0.34, 1.5311),  # 1
    (0.69, 0.31, None),
    (INF, 0.06, None),
    (INF, 0.06, None),
    (3.237, 0.88, 1.5311),  # 5
    (-1.03, 0.11, None),
    (3.107, 0.68, 1.5311),
    (-1.685, 1.43, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10488634B2/table-17")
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
