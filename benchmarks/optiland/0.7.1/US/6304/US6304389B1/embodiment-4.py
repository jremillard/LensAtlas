"""Zoom lens for a small sensor, 9 elements, 1 to 2.83737 mm, f/2.57 to 4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (2.48829, 0.32269, 0.306),
    2: (1.46045, 0.90441, 0.306),
    3: (0.36407, 2.66504, 0.306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.121469, -0.182268, 0.421168, -0.389534),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (2.9394, 0.1578, 1.72916),  # 1
        (1.0611, 0.3519, None),
        (-5.0841, 0.1335, 1.48749),
        (2.2896, 0.0789, None),
        (1.5413, 0.2791, 1.84666),  # 5
        (2.5303, d6, None),
        (INF, 0.1214, None),
        (4.0796, 0.267, 1.804),
        (-4.0796, 0.0243, None),
        (1.0805, 0.4005, 1.60342),  # 10
        (-3.3901, 0.4248, 1.84666),
        (0.9223, 0.1092, None),
        (3.7115, 0.2184, 1.48749),
        (36.4061, 0.625, None),
        (2.5702, 0.3883, 1.804),  # 15
        (34.6151, d16, None),
        (7.7356, 0.3034, 1.66547),
        (-5.1578, 0.1214, None),
        (INF, 0.4053, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6304389B1/embodiment-4")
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
