"""Zoom lens, 5 elements, 5.07 to 14.3 mm, f/3.05 to 5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (15.3719, 7.44162, 1.000422),
    2: (7.60094, 10.86533, 1.000692),
    3: (2.93235, 16.68123, 1.001325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.7574, 0.0018211, -3.2523e-05, 1.4501e-06, -3.2594e-08),
    5: (-1.6195, 0.00075299, -3.8856e-06, -1.6801e-08, 1e-16),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (86.1156, 1.3, 1.8061),  # 1
        (4.3116, 2.0, None),
        (8.0822, 1.4, 1.808095),
        (18.7618, d4, None),
        (5.2613, 2.6, 1.58913),  # 5
        (-180.3166, 0.4, None),
        (INF, 0.4, None),
        (12.6651, 0.8, 1.84666),
        (4.5143, 0.3, None),
        (8.0269, 1.9, 1.54072),  # 10
        (-16.4446, d11, None),
        (INF, 1.703, 1.54437),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7599127B2/example-3")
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
