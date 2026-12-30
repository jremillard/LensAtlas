"""Camera lens, 17 elements, 80 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (740.0, 3.0, 1.517),  # 1
    (INF, 1.0, None),
    (180.615, 2.4, 1.805),
    (48.094, 5.65, 1.607),
    (242.533, 0.1, None),  # 5
    (55.8, 5.9, 1.62),
    (-1034.5, 0.1, None),
    (39.96, 3.9, 1.744),
    (81.34, 27.801, None),
    (126.36, 1.2, 1.691),  # 10
    (13.872, 5.15, None),
    (-33.159, 1.0, 1.62),
    (18.364, 3.1, 1.805),
    (84.0, 8.044, None),
    (-15.981, 1.0, 1.744),  # 15
    (-59.82, 1.733, None),
    (108.104, 3.383, 1.62),
    (-45.822, 0.123, None),
    (74.746, 2.706, 1.62),
    (-113.16, 1.23, None),  # 20
    (INF, 6.15, 1.517),
    (INF, 1.845, None),
    (INF, 2.214, None),
    (36.455, 3.505, 1.62),
    (-116.115, 0.123, None),  # 25
    (19.468, 3.506, 1.62),
    (42.28, 4.92, None),
    (-20.498, 2.645, 1.847),
    (20.498, 3.998, None),
    (1124.045, 4.059, 1.713),  # 30
    (-15.055, 0.123, None),
    (18.079, 2.768, 1.62),
    (69.946, 13.546, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4174153A/table-a-extended")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
