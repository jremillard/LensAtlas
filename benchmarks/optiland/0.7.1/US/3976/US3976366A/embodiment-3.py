"""Wide-angle lens, 11 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (242.62, 21.86, 1.6935),  # 1
    (417.07, 0.55, None),
    (125.42, 8.2, 1.64),
    (62.58, 22.79, None),
    (104.56, 8.2, 1.67),  # 5
    (64.1, 11.38, None),
    (100.38, 8.2, 1.713),
    (67.32, 9.95, None),
    (101.93, 5.47, 1.713),
    (69.36, 9.57, None),  # 10
    (159.73, 23.39, 1.69895),
    (-348.08, 0.82, None),
    (426.77, 5.47, 1.804),
    (47.22, 45.11, 1.62374),
    (-72.21, 8.75, None),  # 15
    (-111.52, 44.94, 1.84666),
    (464.87, 3.28, None),
    (-278.28, 14.59, 1.618),
    (-80.52, 0.82, None),
    (-533.62, 15.58, 1.618),  # 20
    (-110.31, 202.156264, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976366A/embodiment-3")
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
