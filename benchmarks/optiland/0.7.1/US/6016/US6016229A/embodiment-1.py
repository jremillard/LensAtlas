"""Wide angle lens, 7 elements, 4.202 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.21  # no value depends on it

ROWS = [  # radius, thickness, index
    (11.9, 2.5, 1.58144),  # 1
    (30.0, 0.1, None),
    (6.85, 0.8, 1.7725),
    (2.9014, 1.66, None),
    (16.25, 0.7, 1.7725),  # 5
    (3.806, 0.87, None),
    (INF, 5.9, 1.5168),
    (-4.573, 1.5, None),
    (INF, 4.8467, None),
    (30.5, 1.8, 1.84666),  # 10
    (6.9, 3.2, 1.5168),
    (-8.1, 0.1, None),
    (17.58, 2.4, 1.5168),
    (-15.14, 8.4483, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6016229A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:6]))
out["fg2"] = focal_length(build(ROWS[6:8]))
out["fg3"] = focal_length(build(ROWS[9:14]))
out["fg23"] = focal_length(build(ROWS[6:14]))
print(json.dumps(out))
