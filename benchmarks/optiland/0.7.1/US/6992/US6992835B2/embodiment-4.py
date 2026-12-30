"""Zoom lens, 7 elements, 5.25 to 14.86 mm, f/2.85 to 4.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d17
    1: (13.515, 5.5, 0.995592),
    2: (5.431, 9.232, 1.000116),
    3: (0.6, 15.552, 1.004838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000417851, -7.85782e-06, 3.88494e-07, -2.33268e-08),
    7: (0.0, -0.000278892, -1.10032e-05, 1.35004e-06, 9.50839e-08),
    8: (0.0, 0.000488995, -1.34588e-05, 2.55035e-06, 1.91537e-07),
    12: (0.0, -0.000810182, 5.23066e-05, -3.71469e-06, 1.06517e-07),
}  # fmt: skip


def rows(d6, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (52.508, 0.55, 1.835),  # 1
        (6.004, 1.9, None),
        (-174.302, 1.0, 1.5247),
        (26.429, 0.693, None),
        (18.281, 1.608, 1.84666),  # 5
        (-116.979, d6, None),
        (6.711, 2.279, 1.5247),
        (-25.957, 0.1, None),
        (5.875, 1.771, 1.7725),
        (-7.713, 0.5, 1.68893),  # 10
        (3.361, d11, None),
        (38.438, 2.0, 1.5247),
        (-10.974, 1.3, None),
        (INF, 0.7, 1.5168),
        (INF, 0.6, None),  # 15
        (INF, 0.5, 1.56883),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6992835B2/embodiment-4")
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
