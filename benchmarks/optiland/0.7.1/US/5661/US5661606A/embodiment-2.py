"""Zoom lens, 7 elements, 1 to 2.7733 mm, f/3.58 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d15, d16
    1: (1.3404, 0.0511, 1.4712),
    2: (0.3054, 0.2612, 2.1015),
    3: (0.0325, 0.4149, 2.5625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 0.13141, 0.30019, -0.54953, 1.4001),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (2.6074, 0.0648, 1.86994),  # 1
        (0.7646, 0.1619, None),
        (1.726, 0.0648, 1.77279),
        (0.8736, 0.1307, None),
        (1.0055, 0.1619, 1.80458),  # 5
        (2.7768, d6, None),
        (0.8195, 0.1215, 1.58913),
        (3.9093, 0.0405, None),
        (INF, 0.0081, None),
        (0.7632, 0.1336, 1.61272),  # 10
        (9.461, 0.0567, None),
        (-3.2276, 0.2389, 1.79504),
        (0.5282, 0.0445, None),
        (0.9144, 0.1215, 1.60342),
        (-1.6342, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5661606A/embodiment-2")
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
