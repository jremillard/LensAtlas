"""Zoom projection lens F/1.3 with a short afocal zoom attachment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.051  # no value depends on it

POSITIONS = {  # d2, d4, d14
    1: (2.876, 0.218, 0.5352),
    2: (0.196, 2.898, 0.5428),
}


def rows(d2, d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-2.615, 0.098, 1.532),  # 1
        (-10.282, d2, None),
        (5.229, 0.275, 1.641),
        (-5.229, d4, None),
        (3.291, 0.098, 1.623),  # 5
        (1.914, 1.065, None),
        (1.561, 0.116, 1.62),
        (-19.61, 0.01, None),
        (0.732, 0.222, 1.641),
        (4.563, 0.024, None),  # 10
        (-33.403, 0.392, 1.741),
        (0.491, 0.196, None),
        (2.564, 0.105, 1.757),
        (-1.479, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4094587A/table-a")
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
out["f_lens_2"] = focal_length(build(table[2:4]))
out["f_rear"] = focal_length(build(table[6:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
