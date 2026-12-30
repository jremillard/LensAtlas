"""DVD and CD-R lens, 3 cemented pieces, 3.6 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.65  # um
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 0.003002024251, -4.479052221e-05, 9.071357422e-06, -8.541161981e-06),
    4: (-1.0, 0.01272616937, -0.005067044944, 0.0008661727278, -6.301100124e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.6509, 0.1, 1.61761),  # 1
    (2.3346, 2.9, 1.60702),
    (-3.3411, 0.2, 1.61761),
    (-6.6128, 1.5841, None),
    (INF, 0.6, 1.58),  # 5
    (INF, 4.60603e-05, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6498689B2/table-5")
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
