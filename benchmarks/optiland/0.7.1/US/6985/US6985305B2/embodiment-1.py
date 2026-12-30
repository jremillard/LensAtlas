"""Zoom lens, 5 elements, 3.35 to 6.43 mm, f/2.89 to 3.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d6, d13, d15
    1: (7.395, 1.0, 0.885, 1.0),
    2: (3.367, 3.713, 2.2, 1.0),
    3: (1.264, 4.45, 3.567, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0278, -0.00158156, 0.000120459, -5.29088e-06, -1.0851e-06),
    5: (13.15, 9.51305e-05, 4.85233e-05, -2.82705e-05, -1.49929e-06),
    8: (-1.0, 0.00058188, 7.72949e-05, -2.91369e-06, 6.16356e-07),
    12: (0.0, -0.00606802, -6.72632e-06, 1.08011e-05, -2.05541e-06),
}  # fmt: skip


def rows(d4, d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-105.256, 1.25, 1.50914),  # 1
        (3.725, 1.7, None),
        (INF, 4.8, 1.58385),
        (INF, d4, None),
        (14.566, 1.8, 1.50914),  # 5
        (-13.487, d6, None),
        (INF, 0.0, None),
        (4.291, 2.5, 1.50914),
        (-27.904, 0.8, None),
        (-50.0, 1.5, 1.58385),  # 10
        (6.916, 0.9, None),
        (12.944, 1.5, 1.50914),
        (14.26, d13, None),
        (INF, 1.2, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985305B2/embodiment-1")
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
