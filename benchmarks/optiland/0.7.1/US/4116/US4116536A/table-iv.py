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
    (34.666, 2.5, 1.804),  # 1
    (19.851, 6.18, None),
    (40.109, 2.5, 1.804),
    (21.32, 6.14, None),
    (40.941, 5.53, 1.834),  # 5
    (-114.274, 0.1, None),
    (28.479, 1.5, 1.62),
    (11.576, 3.46, None),
    (124.245, 1.2, 1.804),
    (15.67, 12.61, 1.487),  # 10
    (-14.946, 1.12, None),
    (-23.332, 1.2, 1.64),
    (11.206, 4.27, 1.62),
    (-74.899, 1.86, None),
    (24.76, 7.978, 1.613),  # 15
    (-51.619, 6.797, 1.805),
    (45.297, 1.755, None),
    (-69.165, 1.2, 1.805),
    (27.831, 4.9, 1.569),
    (-19.614, 0.1, None),  # 20
    (125.497, 3.29, 1.804),
    (-42.886, 39.62, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4116536A/table-iv")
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
