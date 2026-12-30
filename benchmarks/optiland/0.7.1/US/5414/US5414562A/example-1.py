"""Zoom lens, 13 elements, 6 to 63 mm, f/2.07 to 2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d15, d20, d24
    1: (0.6, 19.25, 5.04, 7.71, 1.998418),
    2: (10.5, 9.35, 2.36, 10.38, 1.992291),
    3: (17.1, 2.75, 10.93, 1.82, 2.044502),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (1.8941, 0.00012368, -4.5856e-06, 3.2546e-07, -6.1608e-09),
    16: (-0.17842, -5.1118e-05, 1.5623e-07, 1.7595e-08, -2.0593e-10),
    22: (-3.9583, 5.2448e-05, -2.0229e-06, 1.4852e-08, -6.111e-10),
}  # fmt: skip


def rows(d5, d11, d15, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (30.938, 0.8, 1.84666),  # 1
        (18.376, 4.65, 1.6968),
        (185.307, 0.15, None),
        (22.413, 2.5, 1.6968),
        (56.876, d5, None),  # 5
        (33.464, 0.6, 1.7725),
        (6.886, 2.7, None),
        (-12.231, 0.55, 1.7725),
        (12.231, 1.0, None),
        (14.914, 1.55, 1.84666),  # 10
        (-188.555, d11, None),
        (19.768, 1.95, 1.58913),
        (-40.712, 0.7, None),
        (-14.261, 1.4, 1.583),
        (-15.951, d15, None),  # 15
        (19.757, 1.4, 1.492),
        (19.099, 0.2, None),
        (21.304, 0.7, 1.84666),
        (8.584, 4.05, 1.6968),
        (-23.894, d20, None),  # 20
        (-20.0, 1.4, 1.492),
        (-16.088, 1.2, None),
        (INF, 4.9, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5414562A/example-1")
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
