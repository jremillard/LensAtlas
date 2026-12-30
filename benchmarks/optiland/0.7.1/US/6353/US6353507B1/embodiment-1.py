"""Zoom lens, 7 elements, 29 to 112 mm, f/5.2 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (3.73, 9.38, 8.676623),
    2: (2.57, 5.03, 26.13695),
    3: (0.25, 1.99, 73.932869),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 6.827e-05, -2.02e-07, 4e-09),
    11: (0.0, 7.968e-05, -1.527e-07, 1.273e-08),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-20.254, 1.0, 1.78908),  # 1
        (-113.479, 0.17, None),
        (-132.557, 1.75, 1.71567),
        (-56.804, d4, None),
        (15.941, 4.35, 1.48749),  # 5
        (-10.198, 1.5, 1.84481),
        (-90.808, 0.9, None),
        (55.452, 2.83, 1.73077),
        (-15.737, 0.75, None),
        (INF, d10, None),  # 10
        (-53.027, 2.69, 1.58547),
        (-22.06, 3.95, None),
        (-9.35, 1.4, 1.80353),
        (-96.112, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353507B1/embodiment-1")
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
