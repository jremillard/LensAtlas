"""Zoom lens, 17 elements, 82 to 196 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d30
    1: (3.5748, 27.4422, 17.5694, 54.03066),
    2: (40.2333, 4.7004, 3.6527, 54.0305),
}


def rows(d8, d15, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (93.943, 3.0, 1.75692),  # 1
        (66.968, 12.0, 1.49782),
        (-591.842, 11.5164, None),
        (82.317, 3.5, 1.80458),
        (70.353, 8.0, 1.5168),  # 5
        (488.183, 1.5452, None),
        (380.326, 3.5, 1.6968),
        (157.177, d8, None),
        (-265.131, 2.0, 1.64),
        (57.108, 5.2, None),  # 10
        (-98.191, 2.0, 1.64),
        (38.71, 5.6, 1.7847),
        (1975.11, 2.5, None),
        (-82.183, 2.5, 1.64),
        (162.906, d15, None),  # 15
        (348.643, 3.8, 1.51835),
        (-94.431, 0.2, None),
        (149.791, 7.8, 1.51835),
        (-44.134, 2.3, 1.7552),
        (-114.778, d20, None),  # 20
        (33.083, 7.0, 1.49782),
        (93.501, 0.2, None),
        (44.457, 5.0, 1.53996),
        (79.986, 1.5, None),
        (71.472, 3.0, 1.80458),  # 25
        (36.691, 17.6, None),
        (66.042, 5.5, 1.62588),
        (-77.523, 4.45, None),
        (-30.215, 3.0, 1.79668),
        (-85.754, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5309284A/embodiment-7")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
