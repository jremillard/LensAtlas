"""Zoom lens, 12 elements, 11.25 to 21.59 mm, f/2.85 to 3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.56  # no value depends on it

POSITIONS = {  # d12, d23, d26
    1: (30.02014, 30.83039, 8.9e-05),
    2: (12.13323, 39.33862, 0.000209),
    3: (1.5434, 49.00113, 0.000409),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.2568, 4.0845e-05, 7.9534e-09, 1.4928e-10, -6.6801e-13),
    19: (-2.9863, 6.2363e-09, 3.8233e-08, 2.5629e-10, -3.2996e-12),
    20: (-1.2082, 2.6128e-05, 2.9162e-08, -2.771e-10, 0.0),
}  # fmt: skip


def rows(d12, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (39.4656, 2.7, 1.7725),  # 1
        (19.1575, 3.8376, None),
        (23.4988, 2.9, 1.8061),
        (12.3518, 8.7545, None),
        (-321.5338, 1.75, 1.8044),  # 5
        (38.1909, 5.6587, None),
        (51.8517, 4.25, 1.74077),
        (-62.4189, 3.67042, None),
        (-49.81, 1.7, 1.883),
        (-634.3371, 0.1, None),  # 10
        (76.0148, 2.8, 1.78472),
        (279.3232, d12, None),
        (INF, 1.0, None),
        (26.6837, 3.5381, 1.53172),
        (-58.7525, 6.6753, None),  # 15
        (-105.7861, 3.2705, 1.48749),
        (-16.5092, 1.66, 1.83481),
        (483.0727, 0.5116, None),
        (31.5949, 9.634, 1.58913),
        (-24.9249, 0.3176, None),  # 20
        (-43.5703, 1.37, 1.8044),
        (23.2096, 7.6628, 1.48749),
        (-18.817, d23, None),
        (INF, 4.65, 1.51633),
        (INF, 1.0, None),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943958B2/example-3")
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
