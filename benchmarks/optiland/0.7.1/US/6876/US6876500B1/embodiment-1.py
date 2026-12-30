"""Telephoto lens, 2 elements, 6.78 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-3.6917, 0.0, 0.17133, 0.0, -0.04396, 0.0, -0.00050041, 0.0, 0.0050369),
    2: (-2.4019, 0.0, 0.15806, 0.0, 0.1535, 0.0, -0.044437, 0.0, 0.016781),
    3: (-6.0107, -0.034199, 0.07205, -0.11363, 0.049707, 0.064963, 0.0016065, -0.020051, -0.0039186),
    4: (-14.104, -0.061089, 0.14457, -0.17482, 0.047195, 0.046892, -0.016917, -0.0071234, 0.0037643),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3694, 1.2, 1.50614),  # 1
    (1.3388, 0.6, None),
    (3.3996, 0.85, 1.50614),
    (5.1383, 3.4, None),
    (INF, 0.3, 1.5168),  # 5
    (INF, 0.03452419, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6876500B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
