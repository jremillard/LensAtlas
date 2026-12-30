"""Zoom lens, 8 elements, 20.3 to 58.8 mm, f/4.65 to 8.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12, d16
    1: (5.7279, 5.5948, 8.5593, 4.998162),
    2: (2.8571, 5.2235, 5.8635, 16.78559),
    3: (3.9901, 3.888, 2.0, 44.55305),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.4931e-05, -1.432e-07, -5.2058e-10, -9.1854e-12),
    7: (0.0, -0.00013899, -7.9048e-07, -4.1477e-09, -4.3632e-11),
    15: (0.0, 5.5881e-06, 7.6576e-07, 1.8428e-09, -2.7028e-10),
}  # fmt: skip


def rows(d2, d8, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-49.8533, 1.32, 1.6968),  # 1
        (24.6628, d2, None),
        (60.9118, 4.0, 1.60342),
        (-19.0463, 0.313, None),
        (-16.3388, 1.25, 1.8061),  # 5
        (-91.8678, 0.1, None),
        (21.9911, 3.3, 1.48749),
        (-29.4038, d8, None),
        (36.3323, 1.2, 1.8061),
        (9.1673, 4.0, 1.58913),  # 10
        (-12.71, 0.8, None),
        (INF, d12, None),
        (-12.0003, 3.0, 1.60342),
        (-9.8697, 3.491, None),
        (-9.4586, 1.8, 1.72916),  # 15
        (-490.0, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793532A/example-2")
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
