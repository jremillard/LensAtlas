"""Zoom lens, 6 elements, 29 to 77.4 mm, f/5.7 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (12.77941, 6.481919),
    2: (7.69942, 19.726034),
    3: (2.41129, 56.525866),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001908, 6.4615e-07, 1.7481e-08),
    10: (0.0, 5.7705e-05, 2.3098e-07, 4.1942e-09),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-24.8564, 3.1663, 1.79952),  # 1
        (25.7838, 0.2463, None),
        (27.6541, 2.1289, 1.52542),
        (40.1702, 0.4329, None),
        (31.0049, 2.9066, 1.51633),  # 5
        (-25.7932, 0.2892, None),
        (55.4266, 7.5628, 1.48749),
        (-12.1423, 1.0, None),
        (INF, d9, None),
        (-40.6204, 2.9057, 1.52542),  # 10
        (-28.0454, 6.119, None),
        (-10.2107, 1.8, 1.7432),
        (-37.885, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-6")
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
