"""Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (11.52, 8.55),
    2: (3.26, 50.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 5.929002e-05, 2.2079505e-07, 1.1889496e-08),
    11: (0.0, 8.871941e-05, 3.7454732e-07, 5.1216085e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-319.19, 1.2, 1.73077),  # 1
        (26.067, 2.1, None),
        (-26.975, 1.2, 1.83481),
        (-185.357, 0.5, None),
        (60.532, 6.7, 1.69895),  # 5
        (-58.445, 1.19, None),
        (14.343, 6.69, 1.48749),
        (-11.421, 1.2, 1.80518),
        (-16.327, 0.1, None),
        (-102.627, 1.5, 1.49186),  # 10
        (-48.561, d11, None),
        (-31.576, 2.95, 1.80518),
        (-15.331, 2.16, None),
        (-13.511, 1.35, 1.834),
        (-32.718, 2.41, None),  # 15
        (-14.205, 1.4, 1.834),
        (-49.509, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5164859A/example-2")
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
print(json.dumps(out))
