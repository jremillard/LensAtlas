"""Zoom lens, 26 elements, 8.9 to 1023.5 mm, f/1.8 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 28
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d24, d27
    1: (2.74, 280.68, 1.15, 3.0),
    2: (100.13, 169.66, 8.92, 8.85),
    3: (180.34, 66.02, 1.97, 39.23),
    4: (199.14, 2.0, 83.44, 2.98),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-4155620.0, 9.64938e-07, -2.11065e-10, 4.00855e-13),
    19: (-76.3858, 1.91972e-07, 2.39994e-11, 3.29461e-16),
    25: (2.26047, -9.56035e-08, -2.25528e-11, 1.13017e-14),
}  # fmt: skip


def rows(d10, d17, d24, d27):
    """Surfaces 1 to 50: radius, thickness, index."""
    return [
        (5793.01429, 6.0, 1.834),  # 1
        (342.03734, 2.31956, None),
        (349.17389, 26.51749, 1.43387),
        (-605.23335, 26.73333, None),
        (325.5112, 20.05077, 1.43387),  # 5
        (-3616.03833, 0.25, None),
        (256.83401, 19.77079, 1.43387),
        (2109.25001, 1.2, None),
        (212.14116, 14.0, 1.496999),
        (398.85802, d10, None),  # 10
        (16798.45555, 2.2, 2.0033),
        (69.0787, 8.46954, None),
        (-91.37436, 1.4, 1.882997),
        (53.8253, 10.47934, 1.95906),
        (-72.94882, 1.93558, None),  # 15
        (-52.81839, 1.6, 1.90366),
        (137.8539, d17, None),
        (140.80509, 9.33322, 1.59282),
        (-462.54928, 0.5, None),
        (161.16576, 10.79574, 1.59282),  # 20
        (-184.35912, 0.2, None),
        (113.12109, 2.5, 1.805181),
        (56.59845, 14.31731, 1.43875),
        (-1547.77025, d24, None),
        (159.8625, 3.5, 1.6668),  # 25
        (90.86623, 8.06085, 1.639999),
        (-2232.09151, d27, None),
        (INF, 2.90925, None),
        (-106.27972, 1.4, 1.816),
        (34.71034, 0.2, None),  # 30
        (31.64649, 6.15981, 1.808095),
        (734.91671, 5.53173, None),
        (-72.8973, 1.4, 1.882997),
        (140.43195, 22.71861, None),
        (-90.86857, 1.8, 1.639999),  # 35
        (194.27351, 2.92242, 1.84666),
        (159.90459, 3.03, None),
        (1087.63312, 6.2309, 1.48749),
        (-47.44488, 0.2, None),
        (-169.19629, 1.6, 1.882997),  # 40
        (54.34597, 9.62001, 1.496999),
        (-39.22444, 0.2, None),
        (1288.47832, 7.47811, 1.548141),
        (-37.7876, 1.6, 1.882997),
        (-92.43419, 0.2, None),  # 45
        (54.60772, 9.79868, 1.48749),
        (-69.81636, 14.0, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),
        (INF, 11.99775, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9244259B2/embodiment-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
