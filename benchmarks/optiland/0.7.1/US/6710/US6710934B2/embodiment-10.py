"""Zoom lens, 7 elements, 7.81 to 22.33 mm, f/2.83 to 5.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (17.525, 8.08, 2.558, 1.409936),
    2: (6.166, 16.365, 2.257, 1.409907),
    3: (2.127, 25.262, 1.405, 1.408975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.693073, -1.96889e-05, 2.12599e-06, -8.92076e-08, 1.04081e-09),
    6: (-3.423521, -5.06532e-06, -7.98962e-06, -1.31727e-07, 1.53389e-09),
    12: (-371.401149, -0.000213806, 5.03883e-06, -1.12616e-07, 1.25043e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (117.0, 1.35, 1.8043),  # 1
        (6.43, 2.38, None),
        (11.9, 2.19, 1.847),
        (38.65, d4, None),
        (INF, 1.0, None),  # 5
        (9.315, 3.1, 1.5145),
        (-17.27, 0.64, None),
        (13.767, 2.15, 1.835),
        (-6.843, 0.6, 1.6727),
        (5.212, d10, None),  # 10
        (16.389, 2.12, 1.5145),
        (-56.428, d12, None),
        (INF, 3.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-10")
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
