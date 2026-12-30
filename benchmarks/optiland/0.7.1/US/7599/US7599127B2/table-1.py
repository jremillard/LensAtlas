"""Zoom lens, 5 elements, 5.95 to 17.2 mm, f/2.91 to 4.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (12.61817, 7.6598, 1.961618),
    2: (6.60987, 10.31884, 1.961647),
    3: (1.0219, 17.46775, 1.961649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5059, -0.000136, -2.7498e-06, -3.5593e-07, 2.6067e-09),
    5: (-0.2256, -0.0003025, -1.6176e-05, 1.432e-14, 1.5867e-16),
    6: (-752.1888, 1.5083e-05, 1e-12, 1e-14, 1e-16),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (79.2937, 1.0287, 1.806098),  # 1
        (4.4955, 1.7775, None),
        (8.0972, 1.3, 1.84666),
        (19.2129, d4, None),
        (4.9081, 1.8, 1.63246),  # 5
        (-65.8043, 0.5, None),
        (INF, 0.6263, None),
        (-7147.4835, 0.8, 1.85026),
        (4.7657, 0.3, None),
        (8.7802, 1.4, 1.618),  # 10
        (-9.6008, d11, None),
        (INF, 0.6, 1.5168),
        (INF, 0.4, None),
        (INF, 0.5, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7599127B2/table-1")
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
