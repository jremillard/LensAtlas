"""Zoom lens, 10 elements, 24.7 to 48.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d10, d20
    1: (21.51, 38.60981),
    2: (1.06, 61.042435),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (279.684, 1.5, 1.883),  # 1
        (43.521, 3.22, None),
        (90.739, 7.3, 1.62004),
        (-99.547, 0.1, None),
        (45.49, 1.4, 1.883),  # 5
        (18.175, 5.93, None),
        (-1067.75, 1.5, 1.64),
        (28.948, 2.66, None),
        (26.732, 3.91, 1.69895),
        (221.127, d10, None),  # 10
        (46.089, 2.46, 1.67),
        (-162.341, 2.4, None),
        (27.215, 1.78, 1.6825),
        (39.045, 0.1, None),
        (20.554, 8.28, 1.59551),  # 15
        (-23.131, 0.0, None),
        (-23.131, 2.51, 1.84666),
        (17.116, 2.3, None),
        (-193.791, 2.29, 1.71736),
        (-22.084, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4241981A/example-1")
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
print(json.dumps(out))
