"""Zoom lens, 9 elements, 1 to 3 mm, f/2.202 to 3.567. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (2.97679, 0.42852, 0.38473),
    2: (1.29485, 1.20648, 0.38476),
    3: (0.28568, 2.60679, 0.38485),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -0.0475934, -0.00666061, 0.0295222),
    17: (0.0, 0.0754543, -0.0368093, 0.0546038),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (3.1167, 0.1857, 1.86994),  # 1
        (1.3558, 0.4262, None),
        (-7.0527, 0.1571, 1.48749),
        (2.185, 0.0071, None),
        (1.718, 0.368, 1.86074),  # 5
        (3.2356, d6, None),
        (INF, 0.1428, None),
        (1.5457, 0.3405, 1.86994),
        (23.9136, 0.0071, None),
        (1.0356, 0.3416, 1.49782),  # 10
        (2.6302, 0.0607, None),
        (-49.2184, 0.2256, 1.86074),
        (0.8474, 0.4891, None),
        (1.5428, 0.3456, 1.79668),
        (24.5336, d15, None),  # 15
        (-22.6776, 0.282, 1.79668),
        (-2.9258, 0.1428, None),
        (INF, 0.5471, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124984A/embodiment-7")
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
