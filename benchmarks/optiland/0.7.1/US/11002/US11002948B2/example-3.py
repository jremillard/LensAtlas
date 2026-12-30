"""Zoom lens, 11 elements, 1 to 2.61 mm, f/1.88 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d7, d8, d17, d19, d21
    1: (0.531915, 3.3044, 0.5797, 0.2609, 0.7009, 0.6602),
    2: (0.683983, 1.6694, 0.3623, 0.582, 1.1534, 0.6319),
    3: (0.90625, 0.1739, 0.3623, 1.3659, 1.3051, 0.6822),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4752, 0.000814917, -0.000545622, 0.000550075, 0.0),
    5: (0.0, 0.0039471, 0.00129184, -0.000811532, 0.000244899),
    9: (0.0, -0.0145337, -0.00129436, 0.00210711, 0.0),
    10: (0.0, 0.0184932, -0.00158735, 0.00246402, 0.0),
    19: (0.0, 0.0286579, -0.0148549, 0.0182968, -0.0135381),
}  # fmt: skip


def rows(d7, d8, d17, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (5.4336, 0.2029, 1.7433),  # 1
        (1.3263, 1.2287, None),
        (-4.7042, 0.2754, 1.51742),
        (-3.0199, 0.1159, 1.7433),
        (8.4897, 0.029, None),  # 5
        (4.768, 0.3188, 2.000694),
        (-42.4081, d7, None),
        (INF, d8, None),
        (1.9341, 0.5072, 1.6935),
        (-6.3173, 0.029, None),  # 10
        (2.5269, 0.4058, 1.497),
        (-4.6473, 0.087, 1.58144),
        (1.3602, 0.3286, None),
        (4.7589, 0.087, 1.7552),
        (1.7894, 0.4638, 1.497),  # 15
        (-2.3687, 0.0, None),
        (INF, d17, None),
        (-25.6245, 0.087, 1.622625),
        (2.7217, d19, None),
        (4.2815, 0.5797, 1.618),  # 20
        (-4.4512, d21, None),
        (INF, 0.0681, 1.5168),
        (INF, 0.1178, None),
        (INF, 0.1014, 1.5168),
        (INF, 0.1855, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11002948B2/example-3")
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
# From surface 21, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
lens = build(table, epd=epd, angle=50.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
print(json.dumps(out))
