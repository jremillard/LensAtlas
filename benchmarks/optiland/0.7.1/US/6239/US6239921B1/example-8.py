"""Camera lens, 5 elements, 5.55 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0038963, -9.8085e-05, -2.6318e-05),
    9: (0.0, -0.00022552, 7.2085e-05, 6.8284e-07),
    10: (0.0, 0.0021821, 1.0796e-05, 7.2248e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-14.041, 1.0, 1.5251),  # 1
    (3.248, 2.191, None),
    (11.415, 1.798, 1.85),
    (-13.01, 2.703, None),
    (INF, 1.0, None),  # 5
    (6.844, 2.529, 1.7725),
    (-8.719, 0.75, 1.75),
    (5.135, 1.715, None),
    (6.722, 2.597, 1.5251),
    (-6.717, 0.919, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 2.397875, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-8")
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
