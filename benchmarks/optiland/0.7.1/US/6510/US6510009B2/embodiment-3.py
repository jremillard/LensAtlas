"""Zoom lens, 7 elements, 28.9 to 89.1 mm, f/5.7 to 11.7. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (13.20496, 7.180977),
    2: (6.77787, 25.254541),
    3: (1.4, 71.882221),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00018091, -1.4262e-06, -6.2784e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-24.5501, 2.9429, 1.79952),  # 1
        (28.6624, 0.6164, None),
        (24.5193, 2.3, 1.52542),
        (44.4142, 0.4471, None),
        (68.1178, 4.3295, 1.48749),  # 5
        (-21.0738, 0.3, None),
        (54.2094, 5.4283, 1.48749),
        (-13.3, 1.0, None),
        (INF, d9, None),
        (-228.6806, 4.0389, 1.48749),  # 10
        (-15.6666, 0.3, None),
        (-23.4751, 1.1, 1.6968),
        (-104.9397, 4.1325, None),
        (-12.0, 1.8, 1.6968),
        (-97.7837, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-3")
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
