"""Camera lens, 6 elements, 4.502 mm, f/3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-7.9573, -0.00446688, 0.00044011, -6.16769e-05, 1.4226e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.269, 0.6, 1.51633),  # 1
    (2.647, 3.89, None),
    (5.079, 1.7, 1.6097),
    (-5.083, 1.37, None),
    (INF, 1.64, None),  # 5
    (-3.259, 0.6, 1.84666),
    (8.29, 0.16, None),
    (54.921, 2.2, 1.804),
    (-4.127, 0.2, None),
    (14.36, 2.2, 1.7725),  # 10
    (-13.003, 1.65, None),
    (INF, 2.2, 1.51633),
    (INF, 1.005704, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833967B2/embodiment-2")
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
