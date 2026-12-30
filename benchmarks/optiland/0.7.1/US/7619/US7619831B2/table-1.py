"""Zoom projection lens, 13 elements, 15.91 to 30.75 mm, f/2.29 to 3.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d11, d23, d25
    1: (23.72, 35.29, 0.4883877),
    2: (8.08, 47.93, 0.4742771),
    3: (1.05, 58.97, 0.4568693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-84.404, 6.5624e-05, -2.5902e-07, 1.9615e-09, -8.5936e-12, 2.0275e-14),
    18: (-48.688, 2.138e-05, 1.0915e-08, -5.4201e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d11, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (71.458, 2.19, 1.6935),  # 1
        (15.254, 5.8, None),
        (-38.182, 1.8, 1.7725),
        (28.522, 6.92, 1.702),
        (-31.788, 3.24, None),  # 5
        (-14.313, 3.33, 1.7725),
        (-30.699, 0.2, None),
        (151.603, 4.13, 1.68893),
        (-25.403, 1.1, None),
        (-22.338, 2.0, 1.6932),  # 10
        (-60.577, d11, None),
        (26.472, 5.66, 1.497),
        (-83.412, 0.2, None),
        (31.252, 3.67, 1.48749),
        (133.171, 3.91, None),  # 15
        (-37.391, 1.65, 1.8042),
        (19.157, 5.34, 1.5176),
        (-119.416, 0.2, None),
        (33.518, 6.25, 1.53172),
        (-28.338, 0.2, None),  # 20
        (-270.436, 1.57, 1.7995),
        (18.929, 7.97, 1.48749),
        (-33.456, d23, None),
        (INF, 3.0, 1.48745),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619831B2/table-1")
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
