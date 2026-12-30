"""Zoom lens, 12 elements, 72.4 to 48.3 mm, f/2.97 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d26
    1: (3.0, 24.411, 20.0, 9.906814),
    2: (20.745, 12.18, 26.0, 9.906524),
    3: (42.387, 2.5, 32.0, 9.90617),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.1771e-06, -1.5279e-11, -5.7687e-13),
}  # fmt: skip


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (490.314, 3.0, 1.62041),  # 1
        (52.502, 8.0, None),
        (123.723, 2.5, 1.62041),
        (46.378, 4.0, None),
        (69.6, 8.0, 1.5834),  # 5
        (-8645.285, d6, None),
        (55.285, 5.0, 1.62041),
        (630.716, 3.0, None),
        (77.736, 3.0, 1.80518),
        (35.712, 2.0, None),  # 10
        (40.82, 5.0, 1.62041),
        (-200.843, d12, None),
        (56.681, 6.0, 1.80518),
        (90.76, 5.0, None),
        (-767.483, 3.0, 1.7856),  # 15
        (49.998, d16, None),
        (-209.96, 2.5, 1.80518),
        (130.313, 4.0, None),
        (-5033.979, 8.0, 1.62041),
        (-55.834, 0.1, None),  # 20
        (116.193, 7.0, 1.62041),
        (-522.272, 0.1, None),
        (54.492, 7.0, 1.62041),
        (120.748, 5.0, None),
        (INF, 40.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-11")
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
