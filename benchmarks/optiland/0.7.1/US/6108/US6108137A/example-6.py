"""Zoom lens, 7 elements, 28.8 to 54.42 mm, f/3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.4961, 8.643, 7.853838),
    2: (3.6316, 6.3995, 12.701877),
    3: (5.4939, 4.1413, 19.726516),
    4: (7.1302, 2.2442, 28.275365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.6993, 0.000110555, 3.35123e-07, -2.67452e-10, 4.1829e-11),
    11: (-0.9945, 4.7071e-05, 1.43544e-08, -3.11084e-10, 3.43313e-12),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-22.7251, 1.122, 1.834),  # 1
        (-43.6376, 0.125, None),
        (23.3116, 3.74, 1.48749),
        (-33.2582, d4, None),
        (INF, 2.494, None),  # 5
        (-12.4066, 3.74, 1.48749),
        (-35.0871, 0.436, None),
        (33.3344, 1.87, 1.8061),
        (13.4682, 4.925, 1.6968),
        (-16.6331, d10, None),  # 10
        (-34.8565, 2.494, 1.80518),
        (-31.662, 2.743, None),
        (-13.886, 1.122, 1.6968),
        (193.6885, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6108137A/example-6")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
