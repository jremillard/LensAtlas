"""Zoom lens, 5 elements, 3.469 to 9.482 mm, f/2.88 to 5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d2, d7, d11
    1: (1.20451, 4.945, 0.45, 0.308),
    2: (1.59787, 1.954, 0.766, 2.961),
    3: (1.87317, 0.644, 1.39, 3.636),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00406344, -0.000177768, -5.00332e-06, 3.96545e-07),
    2: (0.0, 0.00467428, -0.000187404, 0.000219124, -4.92291e-05),
    3: (0.0, -0.00152289, 0.000142892, -5.51317e-05, -1.82257e-05),
    4: (0.0, 0.0034927, 5.8806e-05, -0.000365148, 4.01074e-05),
    6: (0.0, -0.0095499, -0.0182411, 0.0111116, -0.00545217),
    7: (0.0, -0.010804, -0.0058541, 0.00226914, -0.000834719),
    8: (0.0, -0.0170307, 0.0119198, -0.0013432, -0.000305345),
    9: (0.0, -0.00503318, 0.00886177, -0.00198253, 0.000132628),
    10: (0.0, -0.00117859, 0.000103235, -6.24704e-06, -2.70616e-08),
    11: (0.0, -0.000619518, -4.56551e-05, 6.41247e-06, -5.35658e-07),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (31.0357, 0.7, 1.74329),  # 1
        (2.65, d2, None),
        (3.0069, 1.7119, 1.58912),
        (-14.269, 0.9102, None),
        (INF, 0.3884, None),  # 5
        (15.1698, 1.4435, 1.59201),
        (-2.8072, d7, None),
        (-2.5624, 0.6, 1.82114),
        (43.7239, 2.1862, None),
        (13.3396, 1.4254, 1.82114),  # 10
        (-46.2959, d11, None),
        (INF, 0.3, 1.5168),
        (INF, 0.3, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472125B2/example-8")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=47.295)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
