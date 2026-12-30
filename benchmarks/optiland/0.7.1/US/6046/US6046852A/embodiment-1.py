"""Zoom lens, 16 elements, 22.6 to 78 mm, f/4.24 to 7.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d25, d30
    1: (1.845, 11.379, 5.3, 33.801869),
    2: (12.505, 4.4, 1.623, 55.836734),
    3: (19.997, 2.0, 1.0, 66.836765),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, -0.0001047, -3.4147e-07, -5.1713e-10, -1.4464e-11, -1.0659e-17),
}  # fmt: skip


def rows(d5, d13, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (971.931, 1.3, 1.8335),  # 1
        (88.101, 6.55, 1.58913),
        (-137.987, 0.1, None),
        (36.312, 4.25, 1.713),
        (99.372, d5, None),  # 5
        (39.377, 1.1, 1.8042),
        (10.701, 4.4, None),
        (-32.341, 0.95, 1.7545),
        (21.282, 0.3, None),
        (17.036, 3.7, 1.75),  # 10
        (-40.855, 0.94, None),
        (-16.652, 1.3, 1.6968),
        (-66.585, d13, None),
        (INF, 0.5, None),
        (75.184, 1.5, 1.62041),  # 15
        (-61.919, 0.5, None),
        (33.676, 1.215, 1.51728),
        (26.682, 1.0, None),
        (16.915, 1.215, 1.51728),
        (24.253, 1.5, None),  # 20
        (-61.919, 1.31, 1.62041),
        (-32.276, 0.11, None),
        (18.287, 4.71, 1.51742),
        (-14.95, 1.36, 1.80741),
        (126.06, d25, None),  # 25
        (34.239, 4.82, 1.51823),
        (-19.452, 1.47, None),
        (-106.937, 0.1, 1.5179),
        (-45.739, 1.4, 1.805),
        (42.176, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6046852A/embodiment-1")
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
