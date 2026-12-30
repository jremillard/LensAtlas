"""Zoom lens, 13 elements, 22.6 to 78 mm, f/4.1 to 5.73. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d19, d24
    1: (1.845, 10.978, 5.3, 28.95637),
    2: (14.212, 5.009, 1.349, 39.538171),
    3: (19.892, 2.0, 1.0, 43.147052),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -0.0001047, -3.4309e-07, -5.3396e-10, -1.4576e-11, -6.9539e-16),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (108.151, 1.3, 1.8335),  # 1
        (51.344, 6.55, 1.58913),
        (-227.303, 0.1, None),
        (26.595, 4.25, 1.713),
        (50.796, d5, None),  # 5
        (42.937, 1.1, 1.8042),
        (10.592, 4.4, None),
        (-30.198, 0.95, 1.7545),
        (23.104, 0.3, None),
        (18.296, 3.7, 1.75),  # 10
        (-41.997, 0.94, None),
        (-15.369, 1.3, 1.6968),
        (-55.424, d13, None),
        (INF, 0.5, None),
        (24.823, 3.31, 1.62041),  # 15
        (-28.498, 0.11, None),
        (25.329, 4.71, 1.51742),
        (-12.652, 1.36, 1.80741),
        (134.71, d19, None),
        (40.082, 4.82, 1.51823),  # 20
        (-17.987, 1.47, None),
        (-140.644, 0.1, 1.5179),
        (-57.516, 1.4, 1.805),
        (40.734, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285502B1/embodiment-5")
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
