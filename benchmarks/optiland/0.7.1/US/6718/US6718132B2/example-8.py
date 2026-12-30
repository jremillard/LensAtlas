"""Zoom lens, 16 elements, 7.435 to 34.93 mm, f/2.81 to 4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d12, d16, d23, d26
    1: (1.0, 11.605, 6.554, 3.705, 2.129),
    2: (6.285, 6.32, 2.573, 7.148, 2.667),
    3: (11.615, 0.99, 1.01, 9.646, 1.732),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.3384, -8.16702e-06, -6.83542e-08, 5.0119e-10, -2.99601e-12),
    7: (0.0, 0.000135267, -2.9502e-06, 6.64739e-08, -7.9286e-10),
    14: (-3.13741, 0.000103101, -1.7393e-06, -6.7796e-08, 6.72154e-09),
    17: (-1.23838, -2.90971e-05, 1.99782e-06, -7.63156e-08, 8.21115e-10),
    20: (-7.69343, 0.000134716, -1.1139e-06, -4.77502e-08, 7.36021e-10),
    24: (-0.1219, 9.1256e-05, 2.41138e-06, -1.3977e-07, 2.43613e-09),
}  # fmt: skip


def rows(d6, d12, d16, d23, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (39.039, 1.2, 1.84666),  # 1
        (19.608, 2.186, 1.62041),
        (38.055, 0.1, None),
        (19.092, 0.04, 1.5194),
        (19.621, 2.992, 1.72916),  # 5
        (-139.892, d6, None),
        (-59.538, 0.04, 1.5194),
        (-90.088, 0.8, 1.834),
        (7.288, 2.427, None),
        (-14.597, 0.835, 1.48749),  # 10
        (9.669, 1.897, 1.80518),
        (-30287.998, d12, None),
        (INF, 1.0, None),
        (13.442, 0.04, 1.5194),
        (13.284, 1.154, 1.48749),  # 15
        (24.525, d16, None),
        (8.75, 2.923, 1.48749),
        (-29.084, 0.1, None),
        (15.202, 2.49, 1.58913),
        (-14.402, 0.1, None),  # 20
        (-66.558, 2.049, 1.7725),
        (-8.35, 1.542, 1.8061),
        (5.887, d23, None),
        (11.59, 0.08, 1.5194),
        (10.967, 3.295, 1.48749),  # 25
        (-41.067, d26, None),
        (INF, 0.927, 1.54892),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, 0.99, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6718132B2/example-8")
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
