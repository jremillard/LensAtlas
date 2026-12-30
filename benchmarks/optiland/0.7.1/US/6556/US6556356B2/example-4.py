"""Zoom lens, 15 elements, 28.8 to 291 mm, f/3.7 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d23, d30
    1: (3.1536, 29.1283, 6.3125, 39.25575),
    2: (29.5383, 14.9051, 2.3106, 71.096769),
    3: (58.1569, 2.4, 1.0, 97.995436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (10.0, 3.417e-06, 2.4418e-09, -3.5111e-11, 1.7907e-13),
    24: (-6.7212, 1.0672e-05, -4.7687e-08, 1.6611e-10, -2.336e-13),
}  # fmt: skip


def rows(d7, d16, d23, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 3.0, 1.5168),  # 1
        (INF, 3.87, None),
        (88.1069, 2.1, 1.84666),
        (60.2091, 8.65, 1.603),
        (-7599.3615, 0.1, None),  # 5
        (70.5877, 3.65, 1.497),
        (152.8294, d7, None),
        (128.8767, 0.3, 1.55281),
        (117.8333, 1.6, 1.83481),
        (17.9048, 6.2, None),  # 10
        (-39.5006, 1.0, 1.804),
        (98.1734, 0.1, None),
        (39.7284, 4.5, 1.84666),
        (-42.0261, 1.05, None),
        (-25.4767, 1.0, 1.755),  # 15
        (-287.9484, d16, None),
        (INF, 1.0, None),
        (32.3616, 4.2, 1.603),
        (-331.8602, 0.1, None),
        (31.012, 5.45, 1.497),  # 20
        (-66.603, 1.0, None),
        (-38.6691, 1.0, 1.8061),
        (100.0, d23, None),
        (32.1961, 5.8, 1.58913),
        (-40.6126, 2.85, None),  # 25
        (56.0104, 2.05, 1.83481),
        (21.8451, 3.55, None),
        (59.6688, 7.2, 1.58144),
        (-13.3333, 1.0, 1.83481),
        (-83.1316, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6556356B2/example-4")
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
