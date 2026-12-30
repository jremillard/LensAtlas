"""Zoom lens, 6 elements, 4.74 to 16.54 mm, f/2.92 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (16.49, 2.7, 4.78),
    2: (6.45, 7.0, 5.08),
    3: (2.35, 17.78, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5814, 2.649e-05, -1.759e-05, 1.597e-07, 3.392e-09),
    4: (0.0, -0.0001373, 1.587e-05, -3.585e-07, 1.163e-10),
    6: (0.0, -0.0005954, -1.623e-05, -2.576e-06, 2.704e-07),
    11: (0.0, -0.0001834, -4.044e-05, 2.363e-07, -1.862e-08),
    12: (0.0, 6.049e-05, -2.992e-05, -3.988e-07, 3.768e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (219.62, 1.3, 1.665),  # 1
        (5.394, 1.332, None),
        (10.39, 1.7, 1.923),
        (19.494, d4, None),
        (INF, 0.3, None),  # 5
        (4.332, 1.969, 1.805),
        (-24.44, 0.5, 1.755),
        (3.693, 0.582, None),
        (10.572, 1.1, 1.487),
        (-13.751, d10, None),  # 10
        (-268.064, 1.4, 1.75),
        (-13.878, d12, None),
        (INF, 0.9, 1.517),
        (INF, 0.87, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7599126B2/embodiment-5")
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
