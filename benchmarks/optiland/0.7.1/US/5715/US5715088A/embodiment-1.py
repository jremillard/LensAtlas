"""Zoom lens, 12 elements, 83.741 to 191 mm, f/4.73 to 5.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.615, 22.925, 45.20099),
    2: (34.484, 6.526, 61.596814),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (145.0, 4.0, 1.5168),  # 1
        (-321.689, 0.115, None),
        (90.294, 2.0, 1.80458),
        (51.457, 7.0, 1.5168),
        (3697.266, d5, None),  # 5
        (-101.03, 1.2, 1.6516),
        (23.252, 3.5, 1.86074),
        (47.217, 4.83, None),
        (-54.312, 1.0, 1.6516),
        (248.593, d10, None),  # 10
        (103.677, 5.175, 1.50137),
        (-47.132, 0.23, None),
        (79.84, 6.095, 1.5186),
        (-36.209, 1.61, 1.7552),
        (-776.898, 0.92, None),  # 15
        (32.828, 4.14, 1.713),
        (51.637, 46.23, None),
        (-19.967, 2.415, 1.76684),
        (-39.758, 0.23, None),
        (-276.987, 3.22, 1.72825),  # 20
        (-52.023, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715088A/embodiment-1")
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
