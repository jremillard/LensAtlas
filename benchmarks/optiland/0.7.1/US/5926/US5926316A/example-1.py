"""Zoom projection lens for liquid crystal panels, f = 104.02 to 166.44 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (54.65, 95.0),
    2: (0.19, 137.73),
}


def rows(d4, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (1929.596, 3.85, 1.66966),  # 1
        (64.554, 19.97, None),
        (78.744, 4.2, 1.81185),
        (115.892, d4, None),
        (INF, 0.5, None),  # 5
        (138.97, 6.5, 1.69948),
        (-163.844, 0.2, None),
        (52.603, 6.1, 1.69948),
        (193.05, 0.2, None),
        (64.648, 11.32, 1.65175),  # 10
        (40.488, 4.81, None),
        (-89.532, 10.0, 1.73365),
        (60.51, 5.47, None),
        (-56.603, 6.36, 1.60524),
        (-43.074, 0.16, None),  # 15
        (222.053, 5.6, 1.51805),
        (-134.791, d17, None),
        (186.863, 19.0, 1.51805),
        (-167.457, 12.4323, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5926316A/example-1")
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
