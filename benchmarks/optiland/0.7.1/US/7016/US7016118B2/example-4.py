"""Zoom projection lens, 30.8 to 37.0 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20
    1: (6.99, 6.18, 0.7, 7.75, 0.65),
    2: (1.24, 4.35, 5.47, 6.95, 4.25),
}


def rows(d6, d11, d13, d15, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (50.422, 1.8, 1.585),  # 1
        (20.305, 8.33, None),
        (-85.679, 1.55, 1.489),
        (34.782, 0.7, None),
        (32.941, 3.21, 1.839),  # 5
        (63.214, d6, None),
        (46.808, 5.39, 1.839),
        (-125.458, 4.06, None),
        (40.829, 6.45, 1.839),
        (-30.728, 1.35, 1.854),  # 10
        (95.5, d11, None),
        (351.139, 2.6, 1.489),
        (-73.84, d13, None),
        (37.539, 1.0, 1.62),
        (20.131, d15, None),  # 15
        (-13.771, 1.45, 1.854),
        (71.642, 8.08, 1.605),
        (-20.612, 0.15, None),
        (-348.059, 5.52, 1.699),
        (-37.013, d20, None),  # 20
        (76.357, 6.43, 1.812),
        (-82.064, 5.0, None),
        (INF, 30.03, 1.518),
        (INF, 2.837147, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7016118B2/example-4")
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
print(json.dumps(out))
