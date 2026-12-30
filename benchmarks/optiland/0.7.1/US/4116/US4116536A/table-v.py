"""Camera lens, 13 elements, 17.34 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.87  # no value depends on it

ROWS = [  # radius, thickness, index
    (37.687, 2.5, 1.804),  # 1
    (20.59, 6.32, None),
    (44.147, 2.5, 1.804),
    (22.138, 7.47, None),
    (41.27, 5.1, 1.834),  # 5
    (-99.692, 0.1, None),
    (29.488, 1.5, 1.62),
    (11.914, 3.59, None),
    (121.772, 1.2, 1.804),
    (15.49, 13.27, 1.487),  # 10
    (-15.184, 1.65, None),
    (-20.452, 1.2, 1.64),
    (11.716, 4.1, 1.62),
    (-50.477, 1.5, None),
    (22.659, 7.38, 1.613),  # 15
    (-43.247, 6.13, 1.805),
    (36.689, 1.57, None),
    (-212.451, 1.2, 1.805),
    (23.915, 4.86, 1.569),
    (-20.039, 0.1, None),  # 20
    (422.791, 2.95, 1.804),
    (-41.575, 39.62, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4116536A/table-v")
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
