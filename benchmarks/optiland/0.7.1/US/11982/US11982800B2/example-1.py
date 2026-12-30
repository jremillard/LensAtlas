"""Wide projection zoom with an intermediate image, 4.13 to 4.42 mm, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 43
EPD = 0.21  # no value depends on it
DISTANCE = 900.0  # of the object

POSITIONS = {  # d32, d38, d47, d49, d57
    1: (61.2937, 2.0915, 4.2756, 2.0, 1.0),
    2: (54.2046, 9.1806, 3.4209, 2.8546, 1.0),
    3: (48.5142, 14.871, 2.6549, 3.6206, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 7.45268e-07, -8.14203e-08, 2.53592e-11, 0.0),
    8: (-0.780795, -7.49465e-06, -1.35644e-07, -7.05135e-10, 2.49786e-12),
    19: (0.0, 3.09079e-06, -7.38164e-08, -1.02742e-11, 5.47438e-13),
    20: (0.0, 2.18624e-05, -4.25218e-09, -1.01342e-10, 4.55335e-13),
    29: (0.0, 6.98228e-05, -1.75351e-07, 1.04081e-10, 0.0),
    30: (0.0, 4.87896e-06, -1.09352e-07, 2.38951e-11, 0.0),
}  # fmt: skip


def rows(d32, d38, d47, d49, d57):
    """Surfaces 1 to 57: radius, thickness, index."""
    return [
        (77.3493, 4.5, 1.90366),  # 1
        (45.2161, 15.5453, None),
        (117.263, 6.6544, 1.72342),
        (358.152, 1.2, None),
        (72.7917, 2.5, 1.8042),  # 5
        (20.933, 3.6932, None),
        (22.7952, 3.2, 1.80835),
        (11.2966, 7.7791, None),
        (25.3214, 5.3036, 1.8061),
        (240.192, 1.3062, None),  # 10
        (-87.9644, 17.1036, 1.618),
        (-44.7312, 0.2, None),
        (38.4053, 5.9662, 1.497),
        (-37.2318, 1.8001, None),
        (-22.3968, 1.0, 1.86966),  # 15
        (108.1744, 0.5241, None),
        (211.754, 8.9768, 1.497),
        (-20.5593, 0.2, None),
        (-38.202, 6.1026, 1.68948),
        (-22.5155, 4.5304, None),  # 20
        (58.2546, 12.5123, 1.497),
        (-108.647, 0.2, None),
        (120.6071, 6.6121, 1.92286),
        (-283.4983, 0.2, None),
        (28.3974, 8.6775, 1.92286),  # 25
        (47.7115, 14.0017, None),
        (-53.4381, 3.5, 1.80809),
        (35.0135, 4.3242, None),
        (800.0, 3.0, 1.68948),
        (21.5364, 32.9116, None),  # 30
        (-115.3484, 12.461, 1.83481),
        (-41.1516, d32, None),
        (162.2167, 6.0394, 1.8061),
        (-242.7905, 45.619, None),
        (-39.7887, 1.5, 1.738),  # 35
        (71.7574, 2.8948, None),
        (89.339, 7.6136, 1.55032),
        (-34.196, d38, None),
        (26.1427, 5.0736, 1.5927),
        (59.2758, 0.2, None),  # 40
        (26.8905, 1.5, 1.56883),
        (18.7311, 6.4205, None),
        (INF, 23.3995, None),
        (-26.4339, 1.0, 1.738),
        (124.5355, 0.2, None),  # 45
        (99.2307, 5.8092, 1.437),
        (-31.3911, d47, None),
        (47.4075, 7.5856, 1.497),
        (-57.6498, d49, None),
        (33.9388, 1.5, 1.738),  # 50
        (23.363, 6.838, None),
        (30.1531, 7.9599, 1.437),
        (-139.8724, 12.7, None),
        (INF, 25.0, 1.58913),
        (INF, 1.0, None),  # 55
        (INF, 3.0, 1.50847),
        (INF, d57, None),  # 57
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11982800B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
