"""Zoom lens, 6 elements, 6.67 to 18.95 mm, f/4.12 to 7.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d11, d13
    1: (9.56, 1.0, 3.49, 0.4847),
    2: (3.5244, 1.5257, 7.0904, 2.4085),
    3: (1.35, 2.3298, 8.6233, 2.234),
}


def rows(d2, d7, d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (218.5428, 0.8, 1.77621),  # 1
        (6.3192, d2, None),
        (9.3877, 1.1, 1.83962),
        (-18.8141, 0.1, None),
        (3.8661, 1.3, 1.48914),  # 5
        (23.8602, 0.3, None),
        (INF, d7, None),
        (-11.6608, 0.8, 1.85504),
        (3.0676, 1.5, None),
        (69.9035, 1.3, 1.52033),  # 10
        (-5.927, d11, None),
        (-75.2361, 2.2, 1.77621),
        (-8.4665, d13, None),
        (INF, 3.05, 1.51872),
        (INF, 1.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999329A/table-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
