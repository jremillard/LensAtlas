"""Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.47 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d17
    1: (3.5, 9.811, 6.99862),
    2: (7.059, 6.252, 17.074476),
    3: (9.811, 3.5, 30.650793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.9134e-05, 3.0956e-07, 2.0235e-09, 2.1753e-10),
}  # fmt: skip


def rows(d3, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (13.4718, 1.4979, 1.80518),  # 1
        (10.6506, 2.7238, 1.48749),
        (20.152, d3, None),
        (INF, 1.8, None),
        (-10.8115, 1.0, 1.58913),  # 5
        (-24.3782, 1.9453, None),
        (-59.646, 2.2517, 1.6398),
        (-18.0044, 0.1, None),
        (40.4117, 1.0004, 1.80518),
        (18.5561, 3.8955, 1.60729),  # 10
        (-21.372, d11, None),
        (-16.268, 2.0194, 1.6398),
        (-14.0288, 0.2, None),
        (-48.3696, 1.4, 1.7725),
        (296.6189, 5.0, None),  # 15
        (-14.3611, 1.7, 1.72916),
        (-44.1027, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353159A/example-4")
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
