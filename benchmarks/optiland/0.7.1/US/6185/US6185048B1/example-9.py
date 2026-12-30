"""Zoom lens, 8 elements, 5.505 to 15.81 mm, f/2.79 to 4.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d3, d7, d8, d14, d16
    1: (1.1566, 8.2383, 5.6465, 2.0735, 5.186134),
    2: (5.4711, 3.9238, 3.6256, 3.422, 5.858566),
    3: (8.0959, 1.3, 0.936, 4.4638, 7.508443),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00058146, -3.5256e-07, -1.11e-06, 9.7216e-09),
    9: (-0.2184, -0.00051506, -2.2707e-06, 2.5686e-07, -1.0482e-08),
    15: (0.0, -0.0002263, -1.7763e-05, -1.5096e-06, 9.3766e-08),
}  # fmt: skip


def rows(d3, d7, d8, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (19.0896, 1.2, 1.84666),  # 1
        (14.7521, 3.0968, 1.60311),
        (-7692.3867, d3, None),
        (-76.4386, 0.84, 1.7725),
        (4.8598, 1.8112, None),  # 5
        (18.2814, 1.7596, 1.80518),
        (INF, d7, None),
        (INF, d8, None),
        (7.34, 2.6421, 1.58913),
        (-22.1205, 0.15, None),  # 10
        (8.0241, 1.9734, 1.72916),
        (52.4926, 0.15, None),
        (14.0423, 0.7, 1.84666),
        (4.0797, d14, None),
        (10.182, 1.7446, 1.58913),  # 15
        (1133.033, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185048B1/example-9")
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
