"""Zoom lens, 13 elements, 5.46 to 62.65 mm, f/2.07 to 2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d11, d15, d20, d24
    1: (0.6, 21.1, 5.34, 6.49, 2.00316),
    2: (11.34, 10.36, 2.17, 9.66, 2.005034),
    3: (18.5, 3.2, 9.86, 1.97, 2.052453),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.0467, 6.8591e-05, -5.1307e-06, 2.8909e-07, -5.7153e-09),
    16: (0.12191, -5.8456e-05, 4.5601e-07, -2.4028e-08, 2.0014e-10),
    22: (-2.8942, 5.4807e-05, 5.8114e-07, -6.8659e-08, -9.8295e-10),
}  # fmt: skip


def rows(d5, d11, d15, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (33.249, 0.8, 1.84666),  # 1
        (19.871, 6.0, 1.6968),
        (194.076, 0.15, None),
        (23.505, 3.0, 1.6968),
        (58.099, d5, None),  # 5
        (57.012, 0.6, 1.7725),
        (6.554, 2.5, None),
        (-13.847, 0.6, 1.7725),
        (13.847, 1.1, None),
        (15.54, 1.55, 1.84666),  # 10
        (-221.311, d11, None),
        (16.123, 1.85, 1.58913),
        (-194.719, 1.05, None),
        (-13.986, 1.4, 1.492),
        (-12.791, d15, None),  # 15
        (14.894, 1.4, 1.492),
        (17.435, 0.3, None),
        (27.0, 0.7, 1.84666),
        (8.864, 4.05, 1.6968),
        (-25.843, d20, None),  # 20
        (-19.998, 1.4, 1.492),
        (-14.05, 1.5, None),
        (INF, 4.9, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5414562A/example-4")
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
