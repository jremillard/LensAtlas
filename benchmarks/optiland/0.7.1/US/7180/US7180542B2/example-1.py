"""Zoom lens, 12 elements, 5 to 24 mm, f/3.4 to 3.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d19, d23, d29
    1: (0.74, 13.079, 5.906, 3.525, 1.101789),
    2: (10.098, 3.722, 2.05, 7.381, 1.105195),
    3: (12.849, 0.97, 3.216, 6.215, 1.105569),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 0.0013728318, -1.3493699e-05, 4.7509623e-07),
    10: (0.0, 0.001126534, 1.5685648e-05, 4.0463823e-06),
    20: (0.0, 4.8807721e-05, 1.4566395e-06, 2.06893e-07),
    24: (0.0, -0.00096805708, 0.00017138459, -1.3824254e-05),
    25: (0.0, -0.00059943279, 0.00018792404, -1.6040459e-05),
}  # fmt: skip


def rows(d8, d13, d19, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (118.726, 0.85, 1.84666),  # 1
        (15.576, 2.058, None),
        (INF, 11.5, 1.84666),
        (INF, 0.1, None),
        (33.443, 3.0, 1.62041),  # 5
        (-27.845, 0.1, None),
        (19.29, 2.5, 1.63854),
        (569.934, d8, None),
        (-72.357, 0.8, 1.522),
        (6.402, 2.055, None),  # 10
        (-5.258, 0.75, 1.7545),
        (29.887, 1.71, 1.84666),
        (-13.462, d13, None),
        (INF, 0.43, None),
        (15.966, 1.5, 1.8061),  # 15
        (-172.905, 6.573, None),
        (12.407, 2.904, 1.48749),
        (-8.734, 0.85, 1.84666),
        (-60.848, d19, None),
        (7.586, 0.95, 1.84506),  # 20
        (5.428, 1.0, None),
        (6.987, 2.6, 1.53172),
        (-39.112, d23, None),
        (-24.125, 1.5, 1.5251),
        (-49.443, 0.629, None),  # 25
        (INF, 1.3, 1.5168),
        (INF, 0.6, None),
        (INF, 0.7, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7180542B2/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
