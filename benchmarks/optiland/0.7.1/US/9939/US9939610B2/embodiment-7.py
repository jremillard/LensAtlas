"""Camera lens, 4 elements, 2.004 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (-0.423314, 0.00134859, -0.00506936, 0.00169123, 0.00170678, -0.00014972, -0.000688557, 0.00019005),
    7: (-0.929601, 0.0895725, -0.0539842, 0.0831992, -0.0531253, 0.0102294, -0.000436706, 0.000287665),
    8: (-1.45933, 0.0238184, -0.00118161, 0.00211442, -0.000808591, 8.70251e-05, 9.13405e-06, 1.822e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.6, 1.5336),  # 1
    (2.585, 1.9323, None),
    (-2.7288, 2.0, 1.84666),
    (-3.2964, 0.2148, None),
    (INF, 0.395, None),  # 5
    (2.4046, 3.3408, 1.5336),
    (-0.7866, 1.0843, 1.6345),
    (-2.584, 2.1187, None),
    (INF, 0.3, 1.5168),
    (INF, 0.1, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9939610B2/embodiment-7")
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
