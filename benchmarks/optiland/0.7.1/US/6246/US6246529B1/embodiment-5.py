"""Zoom lens, 11 elements, 20.6 to 34.01 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d20
    1: (14.851, 8.485, 36.909249),
    2: (1.2, 1.4, 53.149395),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.67e-06, -1.87e-08, -8.47e-11),
    20: (0.0, 2.53e-06, -6.23e-09, -2.97e-10),
}  # fmt: skip


def rows(d7, d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (54.9, 1.5, 1.7725),  # 1
        (17.929, 7.3, None),
        (71.7, 1.5, 1.804),
        (24.6, 0.28, 1.53256),
        (19.581, 8.93, None),  # 5
        (37.35, 3.05, 1.84666),
        (84.318, d7, None),
        (56.405, 5.0, 1.51742),
        (-23.707, 1.5, 1.804),
        (-59.155, d10, None),  # 10
        (INF, 1.7, None),
        (INF, 2.73, 1.61772),
        (-33.209, 0.1, None),
        (24.406, 5.4, 1.48749),
        (-24.406, 1.5, 1.8061),  # 15
        (135.0, 8.38, None),
        (46.238, 2.08, 1.84666),
        (21.5, 1.73, None),
        (-139.0, 3.0, 1.58913),
        (-22.003, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246529B1/embodiment-5")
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
