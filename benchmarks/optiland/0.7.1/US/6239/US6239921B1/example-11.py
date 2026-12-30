"""Camera lens, 5 elements, 4.45 mm, f/2.87. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0026468, -0.00017738, 4.6293e-06),
    2: (0.0, -0.00010075, -5.8352e-05, -5.4769e-05),
    9: (0.0, -0.00053743, 0.00011163, 4.3934e-07),
    10: (0.0, 0.0015771, 0.00011216, 5.2257e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-14.669, 1.0, 1.5251),  # 1
    (3.184, 4.546, None),
    (11.731, 1.859, 1.85),
    (-13.911, 2.535, None),
    (INF, 1.2, None),  # 5
    (18.535, 2.599, 1.7725),
    (-4.578, 0.75, 1.84666),
    (38.938, 2.807, None),
    (6.681, 2.305, 1.5251),
    (-12.665, 0.5, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 1.999849, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-11")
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
