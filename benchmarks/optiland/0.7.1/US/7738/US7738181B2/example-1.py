"""Zoom lens, 11 elements, 6.5 to 61 mm, f/3.8 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (0.9, 15.40831, 5.02154, 6.51775, 4.209442),
    2: (10.93565, 5.37266, 1.42306, 10.11623, 4.209344),
    3: (13.96348, 2.34483, 8.06457, 3.47472, 4.209325),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.5192, 5.42353e-06, 3.74245e-09, 0.0),
    7: (-0.7463, 0.000370121, 8.82513e-06, 6.13778e-10),
    13: (-0.8679, 0.000100826, 1.60307e-05, -9.8908e-07),
    22: (0.0, -8.66901e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (25.9603, 1.4, 1.94595),  # 1
        (21.0289, 6.1, 1.49782),
        (327.6951, 0.1, None),
        (17.2279, 4.7, 1.49782),
        (129.9432, d5, None),  # 5
        (-2681.7744, 1.0, 1.85049),
        (4.9916, 2.2, None),
        (-38.8019, 1.0, 1.883),
        (11.1696, 0.9, None),
        (11.6255, 1.6, 1.94595),  # 10
        (92.2561, d11, None),
        (INF, 0.5, None),
        (5.3318, 2.1, 1.51633),
        (41.82, 0.1, None),
        (12.6924, 1.0, 1.83481),  # 15
        (5.7137, 0.8, None),
        (-114.0651, 2.0, 1.456),
        (-12.1743, 0.0, None),
        (INF, d19, None),
        (9.288, 1.0, 2.00069),  # 20
        (6.4169, 3.5, 1.456),
        (-19.3341, d22, None),
        (INF, 1.6, 1.54437),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738181B2/example-1")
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
