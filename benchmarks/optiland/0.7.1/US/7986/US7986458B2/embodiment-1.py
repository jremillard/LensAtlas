"""Zoom lens, 14 elements, 1 to 10.93 mm, f/1.85 to 3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d25
    1: (0.133, 3.879, 0.922, 0.172, 0.154663),
    2: (2.975, 1.038, 0.282, 0.811, 0.156697),
    3: (3.778, 0.234, 0.84, 0.253, 0.161564),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.001972, 0.01174, 0.0),
    12: (0.0, -0.01029, 0.0004779, -0.003163),
    13: (0.0, 0.007289, 0.0007875, -0.003288),
    16: (0.0, 0.01352, -0.002648, 0.0),
    20: (0.0, -0.006447, 0.004947, -0.001267),
    21: (0.0, -0.01165, 0.003006, -0.001354),
}  # fmt: skip


def rows(d5, d10, d13, d16, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (22.607, 0.172, 1.847),  # 1
        (4.799, 0.614, 1.697),
        (-23.792, 0.029, None),
        (4.663, 0.376, 1.883),
        (15.758, d5, None),  # 5
        (15.758, 0.114, 1.851),
        (1.565, 0.392, None),
        (-1.899, 0.095, 1.806),
        (1.609, 0.318, 1.923),
        (-18.224, d10, None),  # 10
        (INF, 0.301, None),
        (3.0, 0.416, 1.583),
        (-7.533, d13, None),
        (2.542, 0.095, 1.923),
        (1.615, 0.515, 1.592),  # 15
        (-4.032, d16, None),
        (-60.037, 0.273, 1.946),
        (-2.038, 0.095, 1.847),
        (5.955, 0.133, 1.851),
        (1.799, 0.623, None),  # 20
        (3.42, 0.572, 1.694),
        (-2.286, 0.12, 1.847),
        (-3.981, 1.349, None),
        (INF, 0.313, 1.517),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7986458B2/embodiment-1")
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
