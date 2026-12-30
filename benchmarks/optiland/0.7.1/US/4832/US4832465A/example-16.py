"""Zoom copying lens, 189 mm F/6.7, magnification 0.64 to 1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (8.69, 407.583),
    2: (3.0, 350.335),
    3: (12.22, 254.035),
}


def rows(d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (43.245, 5.73, 1.72916),  # 1
        (130.46, 7.58, None),
        (-216.643, 1.8, 1.61293),
        (41.0, 13.82, None),
        (105.52, 4.31, 1.713),  # 5
        (-109.228, d6, None),
        (219.229, 2.11, 1.50137),
        (84.243, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4832465A/example-16")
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
out["f_first"] = focal_length(build(table[0:6]))
out["f_second"] = focal_length(build(table[6:8]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
