"""Wide-angle lens, 9 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (262.3, 4.73, 1.62299),  # 1
    (80.19, 9.82, None),
    (204.72, 10.79, 1.60311),
    (-473.56, 7.87, None),
    (56.65, 4.29, 1.67),  # 5
    (35.67, 12.95, None),
    (-265.7, 57.68, 1.6223),
    (-135.19, 0.18, None),
    (81.42, 12.82, 1.80518),
    (274.08, 11.32, None),  # 10
    (553.57, 5.54, 1.92286),
    (82.24, 4.39, None),
    (-108.55, 4.46, 1.804),
    (-64.26, 0.18, None),
    (-144.48, 4.46, 1.64769),  # 15
    (121.51, 11.43, 1.726),
    (-77.26, 141.34, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4173395A/example-5")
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
out["bf"] = focus(lens)
print(json.dumps(out))
