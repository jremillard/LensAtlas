"""Wide-angle lens, 8 elements, 1.59 to 2.65 mm, f/7.1 to 16.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.08  # no value depends on it

POSITIONS = {  # d10, d12, d22
    1: (0.35, 2.07319, 0.003375),
    2: (1.92319, 0.5, 0.036922),
}


def rows(d10, d12, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.4, 1.883),  # 1
        (0.8683, 0.5046, None),
        (INF, 0.62, 1.51633),
        (INF, 0.03, None),
        (INF, 0.4, 1.51633),  # 5
        (INF, 0.2545, None),
        (1.2262, 0.5702, 1.90135),
        (0.6244, 0.8714, 1.58913),
        (-1.4901, 0.05, None),
        (INF, d10, None),  # 10
        (-2.1064, 0.35, 1.883),
        (5.4229, d12, None),
        (8.2464, 0.7638, 1.7725),
        (-4.2025, 0.1, None),
        (3.5102, 0.9246, 1.6516),  # 15
        (INF, 0.4526, None),
        (-4.4938, 0.3, 1.84666),
        (4.9157, 0.7487, 1.54072),
        (-5.4931, 1.951, None),
        (INF, 2.0, 1.51633),  # 20
        (INF, 0.7, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
out["ih_1"] = None  # this program cannot calculate it
out["ih_2"] = None  # this program cannot calculate it
print(json.dumps(out))
