"""Zoom lens, 6 elements, 4.50866 to 12.89766 mm, f/2.6317 to 4.5398. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (12.61998, 2.53628, 1.4),
    2: (5.18238, 9.22459, 0.06458),
    3: (1.5, 13.39784, 0.98584),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00061769, -1.371e-05, -1.1507e-06),
    6: (0.0, -0.001095, -1.0073e-05, -9.4151e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (1222.6993, 0.7, 1.7432),  # 1
        (5.1102, 2.3, None),
        (8.6156, 1.8, 1.84666),
        (15.1617, d4, None),
        (INF, 1.2, None),  # 5
        (3.6484, 2.4, 1.7432),
        (14.0, 0.5, 1.76182),
        (2.9849, 0.4, None),
        (9.5353, 1.3, 1.6968),
        (-23.1679, d10, None),  # 10
        (162.2932, 1.8, 1.48749),
        (-9.4592, d12, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),  # 15
        (INF, 0.75, 1.51633),
        (INF, 1.211, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809879B2/example-6")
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
