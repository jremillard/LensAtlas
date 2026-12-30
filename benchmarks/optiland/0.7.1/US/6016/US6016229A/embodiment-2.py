"""Wide angle lens, 7 elements, 4.21 mm, f/3.51. Optiland 0.7.1.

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
    (12.3245, 2.5186, 1.54814),  # 1
    (38.3897, 0.1, None),
    (7.1482, 1.0, 1.77279),
    (2.6536, 1.393, None),
    (11.0226, 1.2, 1.77279),  # 5
    (3.4012, 0.6508, None),
    (129.2026, 4.973, 1.5168),
    (-3.86354, 1.5632, None),
    (INF, 4.0605, None),
    (167.1742, 1.0756, 1.80458),  # 10
    (6.5225, 3.0151, 1.5168),
    (-7.7212, 0.1, None),
    (14.296, 2.6401, 1.5168),
    (-12.3161, 8.2, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6016229A/embodiment-2")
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
