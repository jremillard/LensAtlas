"""Zoom lens, 20 elements, 29 to 294 mm, f/3.63 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23, d36
    1: (0.76465, 32.30941, 9.97212, 17.82244, 50.49823),
    2: (19.63255, 18.92869, 11.34392, 13.70705, 75.19054),
    3: (67.95868, 7.68513, 20.61456, 5.05152, 116.48131),
    4: (93.09529, 1.15708, 24.60172, 3.19284, 122.31625),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (2.1155, 1.1275e-06, 1.0944e-06, 1.4691e-07, -6.298e-10, -1.3207e-10, -7.2066e-12, 0.0, 4.7008e-14),
}  # fmt: skip


def rows(d5, d13, d19, d23, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (132.4066, 2.0, 1.834),  # 1
        (77.5451, 9.0, 1.49782),
        (854.3724, 0.1, None),
        (89.068, 7.5, 1.49782),
        (1038.6458, d5, None),  # 5
        (66.7926, 1.7, 1.772789),
        (19.3055, 8.5, None),
        (-41.6467, 1.5, 1.772789),
        (53.4618, 3.6482, None),
        (45.149, 6.5, 1.69911),  # 10
        (-32.322, 1.2, None),
        (-24.991, 1.4, 1.840421),
        (-90.6965, d13, None),
        (INF, 2.0, None),
        (65.1652, 5.5, 1.5168),  # 15
        (-50.0773, 0.1, None),
        (58.2695, 6.0, 1.48749),
        (-46.0907, 1.7, 1.834),
        (3645.4902, d19, None),
        (-63.5089, 3.0, 1.648311),  # 20
        (-36.5188, 0.8, None),
        (-30.6473, 1.6, 1.603001),
        (-255.2228, d23, None),
        (-104.9337, 1.8, 1.834),
        (74.2827, 7.0, 1.48749),  # 25
        (-34.4285, 0.1, None),
        (36.2477, 8.5, 1.651599),
        (-79.3479, 0.1, None),
        (94.9143, 7.0, 1.48749),
        (-39.0224, 2.0, 1.834),  # 30
        (296.9761, 2.0, None),
        (-122.9844, 1.7, 1.840421),
        (23.3521, 9.0, 1.648311),
        (-90.9369, 2.5, None),
        (-36.5081, 2.5, 1.796681),  # 35
        (-49.2418, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956184A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
