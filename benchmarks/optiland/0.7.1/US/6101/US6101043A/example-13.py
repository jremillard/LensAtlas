"""Camera lens, 11 elements, 5.1 to 48.8 mm, f/2.88 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.5, 12.44, 5.822, 1.0, 5.931529),
    2: (13.388, 4.98, 1.575, 5.247, 5.942315),
    3: (23.79, 0.5, 0.2, 6.622, 5.963455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.0009136, -3.8654e-05, 1.3085e-06, 0.0),
    10: (0.0, 0.00040438, -1.617e-05, -2.0488e-07, 3.6662e-08),
    12: (0.0, -0.00014855, 2.7632e-05, -3.8928e-06, 1.9997e-07),
    14: (0.0, -5.3448e-05, 1.548e-05, -1.8236e-06, 8.0884e-08),
    19: (0.0, -0.0011631, 3.2367e-06, -1.0732e-06, 0.0),
    20: (0.0, 0.00026988, 3.7732e-05, 1.356e-06, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (44.089, 0.8, 1.84947),  # 1
        (22.689, 3.368, 1.48749),
        (-268.849, 0.1, None),
        (20.608, 2.606, 1.4931),
        (103.926, d5, None),  # 5
        (18.124, 0.65, 1.7725),
        (6.084, 4.87, None),
        (-6.916, 0.7, 1.7725),
        (13.205, 1.411, 1.84666),
        (-21.602, d10, None),  # 10
        (INF, 0.5, None),
        (15.792, 1.575, 1.7545),
        (-23.111, 0.6, 1.84666),
        (213.351, d14, None),
        (5.73, 2.725, 1.48749),  # 15
        (141.739, 0.1, None),
        (14.74, 1.783, 1.48749),
        (-16.22, 0.1, None),
        (318.459, 1.0, 1.84889),
        (8.319, d20, None),  # 20
        (INF, 3.4, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101043A/example-13")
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
