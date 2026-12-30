"""Miniature camera lens, 4 elements, 5.457 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.38046, 0.0060178, -0.0012105, 0.00086233, -0.00015712),
    2: (-15.0, 0.015001, -0.0053033, 0.0012331, -0.00029962),
    4: (0.1867, -0.037808, -0.076004, 0.079954, -0.014867),
    5: (-0.74145, 0.00051279, -0.0023878, -0.0021119, 0.0031651),
    6: (-0.30076, -0.037699, 0.016425, -0.00053665, -0.00077077),
    8: (0.0, 0.00022716, 0.0010393, 3.4646e-06, -4.2799e-06),
    9: (-6.6964, -0.02681, 0.0032076, -0.00037062, 1.7192e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.253, 1.288, 1.48749),  # 1
    (-86.056, 0.579, None),
    (INF, 1.036, None),
    (-2.672, 1.199, 1.53048),
    (-1.179, 0.1, None),  # 5
    (-4.423, 1.022, 1.5834),
    (-7.099, 0.2, None),
    (-6.526, 0.956, 1.53048),
    (2.573, 0.5, None),
    (INF, 0.5, 1.5168),  # 10
    (INF, 0.398552, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744570B1/example-4")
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
