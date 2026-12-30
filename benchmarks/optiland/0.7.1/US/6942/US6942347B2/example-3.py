"""Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 3. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12, d14, d17, d22
    1: (12.36, 2.13, 4.04, 6.03, 0.5),
    2: (5.73, 1.56, 4.78, 6.52, 6.47),
    3: (0.73, 1.25, 5.66, 6.29, 11.12),
}


def rows(d8, d12, d14, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (167.569, 4.06, 1.51633),  # 1
        (-125.839, 0.2, None),
        (91.825, 1.6, 1.51633),
        (26.308, 7.95, None),
        (-40.756, 1.35, 1.51633),  # 5
        (40.755, 7.38, None),
        (87.606, 2.62, 1.834),
        (-444.927, d8, None),
        (61.367, 3.9, 1.8061),
        (-73.758, 1.0, None),  # 10
        (-41.435, 1.1, 1.84666),
        (-83.791, d12, None),
        (43.75, 6.08, 1.6968),
        (-79.634, d14, None),
        (INF, 3.64, None),  # 15
        (-156.812, 0.95, 1.51742),
        (23.088, d17, None),
        (-18.035, 1.2, 1.78472),
        (37.206, 6.23, 1.65844),
        (-23.156, 0.2, None),  # 20
        (-120.966, 2.82, 1.834),
        (-40.07, d22, None),
        (51.806, 4.62, 1.79952),
        (-3785.017, 3.0, None),
        (INF, 35.0, 1.51633),  # 25
        (INF, 0.2, None),
        (91.42, 2.0, 1.834),
        (INF, 5.821661, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6942347B2/example-3")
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
