"""Zoom lens, 12 elements, 6.36 to 60 mm, f/2.6 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d26
    1: (1.58729, 22.98517, 9.89944, 2.90783, 1.024719),
    2: (15.69746, 7.63292, 5.01384, 18.06457, 1.024638),
    3: (22.0633, 2.74873, 3.95498, 26.11013, 1.02453),
}

ASPHERES = {  # surface: K, A6, A8
    17: (-1.129, -1.7708e-07, 1.5146e-09),
}  # fmt: skip


def rows(d5, d10, d15, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (49.9711, 1.2, 1.84666),  # 1
        (29.4301, 3.3, 1.696797),
        (5378.9855, 0.1, None),
        (33.8916, 2.3, 1.49782),
        (117.7111, d5, None),  # 5
        (411.5528, 1.0, 1.882997),
        (9.1748, 2.8, None),
        (-14.4058, 1.0, 1.58913),
        (10.8161, 2.3, 1.808095),
        (-352.1299, d10, None),  # 10
        (INF, 0.5, None),
        (14.2018, 2.3, 1.563839),
        (-19.3736, 1.4, None),
        (-12.1858, 1.0, 1.84666),
        (-32.4283, d15, None),  # 15
        (103.3476, 2.2, 1.80432),
        (-16.9719, 0.1, None),
        (8.5267, 3.6, 1.49782),
        (-17.5207, 1.1, 1.882997),
        (9.6921, d20, None),  # 20
        (14.2621, 1.9, 1.531717),
        (75.3615, 5.0, None),
        (INF, 1.6, 1.54437),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7843647B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
