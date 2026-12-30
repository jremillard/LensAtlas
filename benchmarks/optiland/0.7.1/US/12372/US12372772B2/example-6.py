"""Endoscope objective, 6 elements, 0.887 mm, f/8.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.044  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.35, 1.88299),  # 1
    (1.2089, 0.4943, None),
    (INF, 0.35, 2.00069),
    (INF, 0.035, None),
    (INF, 0.3497, 1.95375),  # 5
    (1.2884, 1.5093, 1.7888),
    (-2.1035, 0.8958, None),
    (INF, 0.0765, None),
    (-2.058, 0.4244, 1.497),
    (-1.1806, 0.1, None),  # 10
    (13.3819, 0.6375, 1.497),
    (-0.705, 0.3, 2.00069),
    (-1.1319, 0.3959, None),
    (INF, 1.25, 1.55919),
    (INF, 1.25, 1.55919),  # 15
    (INF, 0.4, 1.47144),
    (INF, 0.0111, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372772B2/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
