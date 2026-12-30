"""Zoom lens, 6 elements, 24.7 to 46.8 mm, f/4.1 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (6.96, 5.37643),
    2: (3.71, 14.003725),
    3: (1.36, 25.824134),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.00031447, -0.00064514, -7.9859e-06, -7.5788e-07, 3.4274e-08),
    8: (0.0050353, -0.00034696, -7.8693e-06, 5.3257e-09, 8.935e-10),
    9: (0.0001911, 0.00014525, 4.4699e-06, -7.834e-08, 1.7827e-09),
    10: (0.00063422, -3.1335e-05, 7.5519e-07, -7.4456e-08, 1.2366e-09),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (14.129, 1.5, 1.66672),  # 1
        (24.826, 1.8, None),
        (-14.829, 0.7, 1.84666),
        (-41.122, 2.6, None),
        (26.799, 2.0, 1.62299),  # 5
        (-25.812, 0.5, None),
        (-14.699, 1.4, 1.58913),
        (-9.163, d8, None),
        (-25.932, 2.0, 1.492),
        (-20.526, 4.24, None),  # 10
        (-7.322, 1.1, 1.72916),
        (-23.179, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933284A/example-3")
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
