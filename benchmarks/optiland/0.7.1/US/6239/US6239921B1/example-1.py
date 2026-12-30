"""Camera lens, 5 elements, 6 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0029534, -0.00014479, 5.1131e-06, 0.0, 0.0),
    4: (0.0, 0.0044462, 2.3604e-06, -1.6909e-06, 0.0, 0.0),
    9: (0.0, 0.00059406, 4.3131e-05, -3.6203e-06, 2.4261e-07, 0.0),
    10: (0.0, 0.0032149, -9.2707e-05, 5.675e-05, -7.5308e-06, 4.4164e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.667, 2.095, 1.84666),  # 1
    (7.636, 0.1, None),
    (5.781, 1.0, 1.5251),
    (2.44, 3.696, None),
    (INF, 1.089, None),  # 5
    (-12.819, 0.75, 1.7985),
    (7.663, 3.435, 1.7725),
    (-5.75, 0.763, None),
    (5.439, 3.498, 1.5251),
    (30.968, 1.164, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 2.008891, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-1")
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
