"""Zoom lens, 10 elements, 46 to 78 mm, f/4 to 6.7. Optiland 0.7.1.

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

POSITIONS = {  # d14, d20
    1: (13.08, 18.623413),
    2: (8.49, 30.336445),
    3: (1.58, 60.244518),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 1.586e-05, 2.594e-08, 2.678e-10),
}  # fmt: skip


def rows(d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (88.699, 2.0, 1.60232),  # 1
        (18.75, 6.41, None),
        (183.0, 2.6, 1.49),
        (-356.636, 1.63, None),
        (46.709, 2.9, 1.62856),  # 5
        (96.903, 4.93, None),
        (19.522, 3.0, 1.6761),
        (26.1, 8.71, None),
        (INF, 1.52, None),
        (33.429, 4.26, 1.51633),  # 10
        (-31.236, 1.4, 1.80518),
        (714.43, 1.0, None),
        (-315.457, 2.2, 1.73077),
        (-31.281, d14, None),
        (-102.437, 3.8, 1.62516),  # 15
        (-24.253, 1.0, None),
        (-37.406, 1.6, 1.77913),
        (-116.511, 4.72, None),
        (-18.335, 2.0, 1.7725),
        (-75.376, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6212018B1/embodiment-2")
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
