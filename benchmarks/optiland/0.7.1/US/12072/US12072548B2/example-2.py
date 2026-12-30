"""Wide projection zoom with an intermediate image, 4.13 to 4.42 mm, example 2. Optiland 0.7.1.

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
    1: (61.1058, 2.0813, 4.2775, 2.0, 1.0),
    2: (54.0166, 9.1705, 3.4235, 2.854, 1.0),
    3: (48.3134, 14.8737, 2.6553, 3.6222, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 7.783e-07, -8.14798e-08, 2.54665e-11, 0.0),
    8: (-0.780737, -7.45302e-06, -1.35381e-07, -7.07149e-10, 2.49573e-12),
    19: (0.0, 3.15412e-06, -7.40643e-08, -8.73806e-12, 5.48746e-13),
    20: (0.0, 2.20679e-05, -3.664e-09, -1.01741e-10, 4.5959e-13),
    29: (0.0, 6.97301e-05, -1.74499e-07, 1.02961e-10, 0.0),
    30: (0.0, 5.00921e-06, -1.09294e-07, 2.35695e-11, 0.0),
}  # fmt: skip


def rows(d32, d38, d47, d49, d57):
    """Surfaces 1 to 57: radius, thickness, index."""
    return [
        (76.9721, 4.5, 1.90366),  # 1
        (45.2571, 15.5533, None),
        (118.8452, 6.5731, 1.72342),
        (362.5317, 1.2, None),
        (72.7807, 2.5, 1.8042),  # 5
        (20.9437, 3.7442, None),
        (22.8061, 3.2, 1.80835),
        (11.2936, 7.8358, None),
        (25.1165, 5.2763, 1.8061),
        (211.6958, 1.3353, None),  # 10
        (-88.9242, 17.2221, 1.618),
        (-44.6095, 0.2, None),
        (37.9782, 5.9281, 1.497),
        (-37.3264, 1.7892, None),
        (-22.432, 1.0, 1.86966),  # 15
        (107.1573, 0.5276, None),
        (207.9409, 8.9943, 1.497),
        (-20.593, 0.2, None),
        (-37.8809, 6.091, 1.68948),
        (-22.4146, 4.6409, None),  # 20
        (58.4879, 12.3903, 1.497),
        (-111.2109, 0.2, None),
        (129.7382, 6.6353, 1.92286),
        (-238.7917, 0.2, None),
        (28.3034, 8.6862, 1.92286),  # 25
        (47.4696, 14.0008, None),
        (-52.9498, 3.5, 1.80809),
        (35.2311, 4.327, None),
        (800.0, 3.0, 1.68948),
        (21.5354, 32.8997, None),  # 30
        (-115.1764, 12.4608, 1.83481),
        (-41.1271, d32, None),
        (161.3494, 6.0498, 1.8061),
        (-244.6993, 45.6573, None),
        (-39.8221, 1.5, 1.738),  # 35
        (71.1855, 2.9006, None),
        (88.5403, 7.6214, 1.55032),
        (-34.1942, d38, None),
        (26.1362, 5.0743, 1.5927),
        (59.2426, 0.2, None),  # 40
        (26.8563, 1.5, 1.56883),
        (18.7207, 6.4399, None),
        (INF, 23.4268, None),
        (-26.368, 1.0, 1.738),
        (125.5557, 0.2, None),  # 45
        (99.5621, 5.8243, 1.437),
        (-31.3527, d47, None),
        (47.7154, 7.5885, 1.497),
        (-57.1928, d49, None),
        (34.004, 1.5, 1.738),  # 50
        (23.3679, 6.7691, None),
        (30.0468, 7.9719, 1.437),
        (-141.3514, 12.7, None),
        (INF, 25.0, 1.58913),
        (INF, 1.0, None),  # 55
        (INF, 3.0, 1.50847),
        (INF, d57, None),  # 57
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12072548B2/example-2")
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
