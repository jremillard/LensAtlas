"""Video lens, 8 elements, 9.28 to 52.5 mm, f/1.87 to 1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (33.841, 2.7, 10.1, 7.0, 7.290869),
    2: (17.447, 19.094, 7.458, 9.642, 7.311339),
    3: (2.001, 34.54, 9.011, 8.089, 7.319089),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-2.0744, 0.00017008, -1.3234e-07, -3.1991e-09),
    11: (-3.168, 2.4628e-05, 1.0635e-07, -2.4008e-10),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (37.547, 1.8, 1.84666),  # 1
        (22.87, 1.3, None),
        (24.162, 6.0, 1.7725),
        (487.593, d4, None),
        (-62.999, 1.0, 1.7725),  # 5
        (9.821, 3.2, None),
        (17.131, 2.7, 1.84666),
        (35.146, d8, None),
        (INF, 1.8, None),
        (67.178, 3.1, 1.67),  # 10
        (-43.313, d11, None),
        (59.009, 1.4, 1.84666),
        (13.829, 5.2, 1.7725),
        (-26.404, d14, None),
        (INF, 6.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155630A/embodiment-7")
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
