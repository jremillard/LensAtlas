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
    (37.743, 2.5, 1.804),  # 1
    (20.766, 6.0, None),
    (41.809, 2.5, 1.804),
    (21.723, 7.79, None),
    (41.399, 5.04, 1.834),  # 5
    (-101.957, 0.1, None),
    (29.194, 1.5, 1.62),
    (11.671, 3.58, None),
    (118.52, 1.2, 1.804),
    (15.54, 12.8, 1.487),  # 10
    (-15.075, 1.37, None),
    (-20.838, 1.2, 1.64),
    (11.454, 5.18, 1.62),
    (-55.089, 0.8, None),
    (22.705, 7.17, 1.613),  # 15
    (-43.192, 6.82, 1.805),
    (37.393, 1.57, None),
    (-194.603, 1.2, 1.805),
    (24.209, 4.84, 1.569),
    (-19.91, 0.1, None),  # 20
    (371.888, 2.95, 1.804),
    (-41.912, 39.62, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4116536A/table-vi")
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
