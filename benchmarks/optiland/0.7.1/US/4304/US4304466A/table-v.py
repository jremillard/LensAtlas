"""Zoom lens, 7 elements, 70 to 145 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15
    1: (65.56, 45.60413),
    2: (0.5, 80.46602),
}


def rows(d4, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-96.562, 2.29, 1.847),  # 1
        (-67.559, 3.72, None),
        (-64.829, 2.15, 1.697),
        (2317.622, d4, None),
        (70.843, 4.26, 1.518),  # 5
        (-258.148, 0.5, None),
        (48.02, 3.9, 1.517),
        (204.877, 3.35, None),
        (INF, 0.5, None),
        (37.433, 9.23, 1.583),  # 10
        (200.054, 1.09, None),
        (639.684, 12.0, 1.847),
        (23.1, 21.78, None),
        (56.09, 2.23, 1.847),
        (138.502, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4304466A/table-v")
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
