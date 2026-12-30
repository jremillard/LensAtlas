"""Fast objective of great length, f = 75.5 mm, F/1.13, with glass blocks between its two groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (114.11, 11.7, 1.65),  # 1
    (-238.65, 1.0, None),
    (-161.86, 5.0, 1.65),
    (500.75, 5.0, None),
    (INF, 105.7, 1.61),  # 5
    (INF, 1.1, None),
    (51.88, 14.3, 1.69),
    (266.16, 0.9, None),
    (45.0, 12.8, 1.69),
    (384.39, 0.01, None),  # 10
    (387.12, 6.8, 1.77),
    (26.12, 5.0, None),
    (34.0, 14.7, 1.69),
    (176.2, 2.4, None),
    (-54.84, 2.0, 1.79),  # 15
    (337.33, 1.2, None),
    (INF, 11.3, 1.51),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815834A/embodiment-2")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
