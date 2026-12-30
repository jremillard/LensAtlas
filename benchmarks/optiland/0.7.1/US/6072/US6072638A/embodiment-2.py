"""Zoom lens, 7 elements, 21.5 to 61 mm, f/4.8 to 9.8. Optiland 0.7.1.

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
    1: (7.57, 6.222478),
    2: (4.12, 18.581764),
    3: (1.77, 42.451632),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 0.0001509, -8.483e-07, 2.893e-08),
    10: (0.0, 0.0001896, -9.211e-07, 7.529e-08),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-15.374, 1.0, 1.83481),  # 1
        (8.292, 3.03, 1.69657),
        (-31.803, 0.35, None),
        (11.971, 3.02, 1.48749),
        (-8.189, 1.16, 1.84499),  # 5
        (-49.698, 1.14, None),
        (36.776, 2.26, 1.73077),
        (-12.326, 0.65, None),
        (INF, d9, None),
        (-63.046, 2.1, 1.58547),  # 10
        (-23.439, 3.5, None),
        (-7.143, 1.2, 1.78823),
        (-55.882, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6072638A/embodiment-2")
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
