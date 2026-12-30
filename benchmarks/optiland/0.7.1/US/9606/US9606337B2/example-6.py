"""Zoom lens, 30 elements, 9.27 to 713.71 mm, f/1.76 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 31
EPD = 0.46  # no value depends on it

POSITIONS = {  # d10, d20, d22, d30
    1: (2.5512, 280.2287, 8.3473, 2.3437),
    2: (185.1434, 26.204, 5.5415, 76.5819),
    3: (189.5366, 3.9658, 1.2476, 98.7208),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.7395225e-07, -4.8949478e-11, 1.8491556e-13, -1.9679971e-16),
    22: (0.0, 1.1987876e-07, 2.4237606e-11, -2.9894229e-15, -3.3833557e-19),
    26: (0.0, -4.888378e-07, 2.3182674e-11, -3.2052197e-15, 9.7256769e-20),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 59: radius, thickness, index."""
    return [
        (3475.3702, 4.4, 1.834),  # 1
        (372.4955, 5.0357, None),
        (366.9209, 23.9056, 1.43387),
        (-682.9236, 32.9837, None),
        (454.1605, 18.2207, 1.43387),  # 5
        (-986.979, 0.11, None),
        (253.2817, 19.6205, 1.43387),
        (1947.2332, 2.0966, None),
        (173.1049, 13.3055, 1.43875),
        (292.3182, d10, None),  # 10
        (841.9448, 2.8, 1.95375),
        (64.1193, 5.991, None),
        (-139.9177, 1.7, 2.001),
        (103.9852, 6.2479, None),
        (-79.6795, 1.7, 1.95375),  # 15
        (86.5057, 6.0539, 1.84666),
        (-153.6438, 0.12, None),
        (487.2966, 11.2129, 1.80809),
        (-38.0425, 1.7, 1.816),
        (-403.3473, d20, None),  # 20
        (152.9719, 9.0813, 1.59282),
        (-317.0888, d22, None),
        (126.9262, 12.2707, 1.437),
        (-172.5904, 2.0, 1.5927),
        (-585.3741, 0.12, None),  # 25
        (225.139, 9.6209, 1.437),
        (-151.7222, 0.12, None),
        (263.3903, 2.0, 1.8),
        (88.7553, 11.732, 1.437),
        (-232.3846, d30, None),  # 30
        (INF, 4.1987, None),
        (-163.6964, 1.5, 1.788),
        (66.6579, 0.12, None),
        (46.2167, 4.085, 1.76182),
        (152.4046, 2.8557, None),  # 35
        (-98.8029, 1.5, 1.48749),
        (67.8883, 8.212, None),
        (-103.2169, 1.8, 1.83481),
        (62.9851, 10.1794, 1.84666),
        (-74.4274, 0.8479, None),  # 40
        (-63.4207, 3.4958, 1.95375),
        (101.4326, 7.1124, 1.60311),
        (-57.804, 0.12, None),
        (127.8051, 19.0888, 1.61772),
        (-5769.3694, 7.1792, None),  # 45
        (244.7704, 5.729, 1.58913),
        (-108.1583, 0.12, None),
        (234.3868, 7.4062, 1.95375),
        (50.8661, 0.7019, None),
        (51.8722, 7.3813, 1.58913),  # 50
        (-74.1423, 0.15, None),
        (64.9784, 5.7488, 1.48749),
        (-92.6312, 3.8115, 1.95375),
        (-6201.4507, 0.25, None),
        (INF, 1.0, 1.51633),  # 55
        (INF, 0.0, None),
        (INF, 33.0, 1.60863),
        (INF, 13.2, 1.51633),
        (INF, 17.537, None),  # 59
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9606337B2/example-6")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
