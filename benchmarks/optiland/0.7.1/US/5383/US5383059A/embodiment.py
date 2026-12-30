"""Lens for a film scanner or microfilm projector that focuses at a constant magnification of 1/18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d16
    1: (2.05, 22.796, 0.07943915),
    2: (2.691, 21.877, 0.08060272),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-178.168, 1.0, 1.78831),  # 1
        (15.006, 1.6, None),
        (16.244, 2.7, 1.683),
        (50.962, d4, None),
        (18.26, 2.2, 1.67003),  # 5
        (288.268, 0.4, None),
        (10.96, 2.5, 1.72),
        (23.753, 0.55, None),
        (701.399, 2.2, 1.80518),
        (9.248, 2.5, None),  # 10
        (18.96, 2.8, 1.56567),
        (-23.961, 13.5, None),
        (-13.376, 1.7, 1.4931),
        (-24.209, d14, None),
        (INF, 3.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5383059A/embodiment")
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


out = {}
table = rows(*POSITIONS[1])
out["f1"] = focal_length(build(table[0:4]))
out["f2"] = focal_length(build(table[4:14]))
print(json.dumps(out))
