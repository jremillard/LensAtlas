"""Zoom lens, 17 elements, 5.496 to 31.029 mm, f/2.63 to 3.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d11, d15, d24, d27
    1: (1.476, 12.182, 7.287, 2.499, 2.659),
    2: (7.03, 6.629, 2.468, 7.461, 2.515),
    3: (12.668, 0.99, 1.01, 9.022, 2.413),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000452605, -6.88402e-06, 1.17635e-07, -1.12305e-09),
    13: (-3.48618, 0.000215747, -1.09049e-05, 1.31234e-06, -6.96078e-08),
    16: (-1.1847, -1.54271e-05, 1.52593e-06, -1.6349e-07, 9.46817e-10),
    19: (-10.36925, -0.000114874, -4.06197e-06, 2.81367e-07, -6.4564e-10),
    27: (0.0, -0.000136885, -4.7943e-06, 2.58969e-07, -4.22551e-09),
}  # fmt: skip


def rows(d5, d11, d15, d24, d27):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (31.327, 1.2, 1.84666),  # 1
        (17.125, 3.083, 1.48749),
        (177.033, 0.1, None),
        (21.6, 2.134, 1.8042),
        (255.462, d5, None),  # 5
        (-20.73, 0.04, 1.5194),
        (-31.238, 0.8, 1.8061),
        (6.709, 1.904, None),
        (-12.18, 0.8, 1.48749),
        (10.48, 1.805, 1.84666),  # 10
        (-64.972, d11, None),
        (INF, 1.0, None),
        (11.132, 0.04, 1.5194),
        (11.064, 1.129, 1.58913),
        (17.841, d15, None),  # 15
        (8.034, 0.08, 1.5194),
        (8.803, 2.757, 1.48749),
        (-23.535, 0.489, None),
        (19.515, 0.04, 1.5194),
        (22.991, 1.715, 1.58913),  # 20
        (-30.463, 0.1, None),
        (15.964, 1.408, 1.64769),
        (71.516, 0.8, 1.84666),
        (5.155, d24, None),
        (10.168, 2.216, 1.48749),  # 25
        (-30.672, 0.04, 1.5194),
        (-37.562, d27, None),
        (INF, 0.927, 1.54892),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),  # 30
        (INF, 0.99, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6718132B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
