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
    (35.09, 2.5, 1.804),  # 1
    (19.74, 6.21, None),
    (39.676, 2.5, 1.804),
    (21.457, 5.21, None),
    (41.114, 5.53, 1.834),  # 5
    (-118.448, 0.1, None),
    (28.578, 1.5, 1.62),
    (11.69, 4.0, None),
    (161.824, 1.2, 1.804),
    (16.025, 12.61, 1.487),  # 10
    (-14.996, 1.39, None),
    (-23.292, 1.2, 1.64),
    (11.348, 4.27, 1.62),
    (-63.269, 2.64, None),
    (24.967, 7.98, 1.613),  # 15
    (-54.338, 6.8, 1.805),
    (43.169, 1.07, None),
    (-76.151, 1.2, 1.805),
    (27.065, 4.9, 1.569),
    (-20.264, 0.1, None),  # 20
    (142.684, 3.29, 1.804),
    (-40.88, 39.62, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4116536A/table-ii")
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
