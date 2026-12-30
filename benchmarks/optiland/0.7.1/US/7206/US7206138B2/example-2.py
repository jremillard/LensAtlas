"""Zoom lens, 7 elements, 5.46 to 15.8 mm, f/3.06 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (18.14, 2.79, 3.11),
    2: (8.47, 7.06, 2.84),
    3: (2.35, 13.5, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-7.0, 0.000368, -2.89e-05, 7.08e-07),
    14: (0.0, 0.000515, -3.11e-06, 4.04e-08),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (15.8143, 1.0, 1.83932),  # 1
        (7.2147, 2.9, None),
        (-1207.1502, 0.97, 1.73234),
        (13.2825, 0.5, None),
        (9.9545, 2.0, 1.79173),  # 5
        (27.4165, d6, None),
        (INF, 0.8, None),
        (9.8326, 3.6, 1.58547),
        (-13.1652, 0.51, None),
        (11.9431, 2.6, 1.79196),  # 10
        (-6.6465, 0.8, 1.67765),
        (4.5793, d12, None),
        (-39.0527, 2.2, 1.5277),
        (-7.9487, d14, None),
        (INF, 0.96, 1.54979),  # 15
        (INF, 0.6, None),
        (INF, 0.5, 1.51825),
        (INF, 0.7, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206138B2/example-2")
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
