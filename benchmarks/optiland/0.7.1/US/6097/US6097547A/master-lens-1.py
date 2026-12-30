"""Zoom lens, 10 elements, 25.1 to 99.9 mm, f/4.5 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d16, d20
    1: (1.0, 27.595, 5.469, 33.66),
    2: (13.75, 12.388, 2.906, 46.66),
    3: (26.349, 2.132, 1.0, 63.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.9181e-05, 1.3889e-07, 3.1922e-10, 1.5436e-12),
    19: (0.0, -7.7482e-05, -3.2732e-07, 2.5377e-09, -2.143e-11),
}  # fmt: skip


def rows(d3, d9, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (57.809, 2.0, 1.84666),  # 1
        (37.754, 5.9, 1.72916),
        (772.201, d3, None),
        (INF, 1.2, 1.7725),
        (20.886, 6.6, None),  # 5
        (-62.168, 1.2, 1.7725),
        (28.92, 0.2, None),
        (26.984, 2.9, 1.84666),
        (-3780.748, d9, None),
        (INF, 1.0, None),  # 10
        (35.133, 2.2, 1.51633),
        (-148.923, 0.2, None),
        (18.464, 2.4, 1.48749),
        (125.952, 1.6, None),
        (-20.686, 1.2, 1.84666),  # 15
        (-61.416, d16, None),
        (25.457, 3.1, 1.65844),
        (-54.972, 5.4, None),
        (127.57, 1.2, 1.7725),
        (25.264, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6097547A/master-lens-1")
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
