"""Zoom lens for digital cameras, 10 elements, 7.3 to 21 mm, f/1.85 to 2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d18, d20
    1: (1.0, 15.72, 9.83, 2.46, 1.91, 1.0),
    2: (10.98, 5.74, 5.53, 5.27, 3.4, 1.0),
    3: (15.22, 1.5, 1.5, 7.38, 5.31, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (4.613, -0.000143478, -4.77173e-07, -8.6461e-08, 2.69691e-09, -4.11642e-11),
    17: (-2.084, 4.47376e-05, -2.66743e-06, 2.51847e-07, -1.35039e-08, 2.23343e-10),
}  # fmt: skip


def rows(d2, d7, d8, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (28.851, 4.51, 1.48749),  # 1
        (271.369, d2, None),
        (28.012, 1.4, 1.84666),
        (8.741, 5.47, None),
        (-29.323, 1.0, 1.48749),  # 5
        (11.662, 3.67, 1.84666),
        (64.495, d7, None),
        (INF, d8, None),
        (17.6, 3.52, 1.58913),
        (-42.139, 0.2, None),  # 10
        (11.049, 4.9, 1.7725),
        (132.927, 0.9, 1.84666),
        (7.51, d13, None),
        (10.059, 2.9, 1.7725),
        (29.0, 1.22, 1.62004),  # 15
        (8.738, 0.64, None),
        (10.354, 2.71, 1.58913),
        (-591.785, d18, None),
        (INF, 3.5, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510008B1/embodiment-1")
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
