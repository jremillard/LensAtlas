"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-59.1814, -0.1212, 0.31625, -0.97874, 0.98482),
    3: (-3.19, -0.098717, 0.0025463, -0.0026289, 0.0074538),
    4: (12.0804, -0.024281, -0.031148, 0.022428, 0.00062579),
    5: (-7.2129, -0.067698, 0.046894, -0.019662, 0.0017027),
    6: (0.0, -0.092594, 0.069802, -0.017483, -0.00057216),
    7: (-2.7819, -0.052887, 0.0006656, 0.0048128, -0.0005775),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-9.686, 1.6384, 1.52542),
    (-0.6937, 0.1018, None),
    (-5.1048, 0.6, 1.70514),
    (0.8648, 0.3762, None),  # 5
    (6.5333, 1.4299, 1.52542),
    (-1.4995, 1.0, None),
    (INF, 1.0, 1.51633),
    (INF, 0.7389, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-3")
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
