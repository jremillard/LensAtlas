"""Miniature camera lens, 4 elements, 4.717 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.8521, -0.002602, 0.03443, -0.01843, -0.02901, 0.1047, -0.09235, 0.02047, 0.0003561),
    2: (-100.0, 0.003549, -0.02162, 0.01659, -0.06643, 0.004126, -0.05952, 0.1121, -0.05567),
    3: (-51.0, -0.009587, 0.0271, -0.08252, 0.06999, -0.1225, -0.04961, 0.1822, -0.08246),
    4: (-4.15, 0.02878, -0.06447, 0.2219, -0.1553, -0.06888, 0.05433, 0.09366, -0.05058),
    5: (-10.353, -0.002037, -0.0455, 0.02696, 0.04945, -0.07914, -0.004027, 0.05498, -0.02564),
    6: (-51.0, -0.1955, 0.01197, 0.0742, -0.02713, -0.0134, 0.005953, 0.007788, -0.003395),
    7: (-96.0, -0.1766, -0.03063, -0.009553, 0.01795, 0.01107, -0.002642, -0.001235, 0.0001368),
    8: (-9.104, -0.1027, 0.02585, -0.02651, 0.02519, -0.01502, 0.002023, 0.001414, -0.0004155),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.711, 0.806, 1.531),  # 1
    (37.803, 0.1, None),
    (9.178, 0.479, 1.614),
    (2.792, 0.823, None),
    (-12.29, 0.959, 1.531),  # 5
    (-2.612, 0.583, None),
    (-4669.247, 0.492, 1.51),
    (1.941, 0.7, None),
    (INF, 0.145, 1.516),
    (INF, 0.106, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116014B2/example-5")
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
