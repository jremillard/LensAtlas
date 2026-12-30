"""Zoom lens, 23 elements, 8.75 to 127 mm, f/1.71 to 2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d9, d19, d22
    1: (0.6404, 39.2006, 7.4568),
    2: (30.2392, 5.5242, 11.5344),
    3: (39.6871, 3.6354, 3.9752),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.6356e-07, 1.8109e-11, -1.7028e-14),
    15: (0.0, -4.7228e-05, 4.1317e-08, -1.6405e-09),
}  # fmt: skip


def rows(d9, d19, d22):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (-978.501, 1.9, 1.80518),  # 1
        (118.936, 2.3, None),
        (133.153, 0.1, 1.49521),
        (142.776, 10.75, 1.43875),
        (-155.227, 7.12, None),  # 5
        (85.648, 9.2, 1.59319),
        (-398.42, 0.1, None),
        (47.447, 7.75, 1.59319),
        (149.649, d9, None),
        (169.263, 0.9, 1.90265),  # 10
        (12.563, 5.3, None),
        (-30.363, 2.75, 1.86074),
        (-15.603, 0.9, 1.7481),
        (50.801, 0.14, 1.49521),
        (37.232, 0.1, None),  # 15
        (32.336, 5.6, 1.6175),
        (-18.364, 1.1, None),
        (-14.718, 1.0, 1.84042),
        (-28.462, d19, None),
        (-25.695, 0.9, 1.80411),  # 20
        (46.681, 2.45, 1.86074),
        (-204.906, d22, None),
        (-65.56, 2.7, 1.4645),
        (-30.84, 0.1, None),
        (63.507, 3.85, 1.4645),  # 25
        (-117.968, 0.1, None),
        (57.777, 7.25, 1.4645),
        (-36.073, 1.7, 1.86994),
        (-78.383, 35.91, None),
        (36.172, 6.4, 1.4645),  # 30
        (-55.826, 0.7, None),
        (-78.182, 1.5, 1.86994),
        (27.506, 7.0, 1.4645),
        (-52.824, 0.1, None),
        (204.671, 5.4, 1.50137),  # 35
        (-26.524, 1.5, 1.84042),
        (-84.293, 0.1, None),
        (29.647, 4.6, 1.4645),
        (-441.751, 10.0, None),
        (INF, 30.0, 1.60342),  # 40
        (INF, 16.2, 1.5168),
        (INF, 1.32, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579172A/table-14")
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
