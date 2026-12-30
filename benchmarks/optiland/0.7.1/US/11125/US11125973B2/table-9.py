"""Miniature camera lens, 4 elements, 3.02 mm, f/0.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.6424, -0.03129, 0.05392, -0.0586, 0.04136, -0.01738, 0.00384, -0.00038),
    2: (-5.622, -0.036, 0.02173, 0.0128, -0.01129, 0.002, -9e-05, 0.0),
    3: (-2.107, -0.05234, -0.1265, 0.1054, -0.03825, 0.0096, -0.00171, 0.00014),
    4: (-0.1051, -0.00064, -0.1829, 0.08824, -0.00656, -0.00917, 0.00368, -0.00045),
    5: (92.09, 0.1682, -0.179, 0.1355, -0.07045, 0.02075, -0.00251, -2e-05),
    6: (-99.0, -0.1202, 0.04382, 0.1129, -0.143, 0.07327, -0.01783, 0.00169),
    7: (-0.6106, -0.09522, -0.01529, -0.00327, 0.00237, -0.0003, -1.1e-06, -9.6e-15),
    8: (-0.466, 0.04899, -0.1244, 0.05591, -0.01479, 0.00236, -0.00021, 1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.0551, 0.7972, 1.5825),  # 1
    (2.0633, 0.276, None),
    (1.4325, 0.3778, 1.5354),
    (1.7861, 0.3659, None),
    (18.3677, 0.6934, 1.5354),  # 5
    (-4.1003, 0.1453, None),
    (1.2888, 0.4129, 1.5354),
    (1.6286, 0.5349, None),
    (INF, 0.3051, 1.5084),
    (INF, 0.7207, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11125973B2/table-9")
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
