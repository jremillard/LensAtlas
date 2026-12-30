"""Zoom lens, 8 elements, 28.09 to 48.06 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16
    1: (25.34, 38.18222),
    2: (2.26, 51.89367),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (113.512, 3.5, 1.51825),  # 1
        (INF, 0.1, None),
        (95.689, 1.46, 1.64368),
        (17.951, 8.9, None),
        (-70.316, 1.2, 1.73234),  # 5
        (49.671, 1.63, None),
        (37.333, 4.5, 1.80401),
        (-229.69, d8, None),
        (46.763, 7.16, 1.61377),
        (-57.086, 0.4, None),  # 10
        (20.23, 2.75, 1.6177),
        (60.638, 2.98, None),
        (-68.403, 8.02, 1.79177),
        (20.304, 2.14, None),
        (100.85, 3.47, 1.64268),  # 15
        (-25.935, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4413887A/embodiment-2")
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_F"] = focal_length(build(table[0:8]))
out["f_R"] = focal_length(build(table[8:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
