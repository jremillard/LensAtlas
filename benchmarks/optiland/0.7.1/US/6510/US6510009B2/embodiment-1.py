"""Wide-angle zoom lens for a compact camera, 7 elements, 28.8 to 77.7 mm, f/5.7 to 10.5. Optiland 0.7.1.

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
    1: (13.27193, 7.2297),
    2: (6.91897, 25.0261),
    3: (2.33952, 59.6578),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.00019056, 8.5539e-07, 1.018e-08),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-22.933, 1.3099, 1.7859),  # 1
        (27.9037, 0.6858, None),
        (30.8202, 2.3, 1.52542),
        (46.3413, 1.2565, None),
        (79.2844, 2.837, 1.48749),  # 5
        (-18.8393, 0.5, None),
        (61.2786, 7.6434, 1.48749),
        (-12.499, 1.0, None),
        (INF, d9, None),
        (-250.5495, 3.5567, 1.48749),  # 10
        (-18.4622, 0.3, None),
        (-39.0092, 1.3, 1.71999),
        (999.9476, 4.7475, None),
        (-12.0, 1.8, 1.6968),
        (-95.2658, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-1")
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
