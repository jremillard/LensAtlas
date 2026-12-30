"""Lens with several focus positions, 8 elements, 124.68 to 124.06 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d14, d16
    1: (20.59, 2.75, 59.079866),
    2: (4.08, 4.74, 73.592999),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (88.489, 7.56, 1.618),  # 1
        (-1254.882, 0.1, None),
        (63.947, 6.04, 1.618),
        (152.749, 2.51, None),
        (1529.856, 3.0, 1.6668),  # 5
        (74.987, 23.89, None),
        (-46.52, 1.9, 1.53172),
        (69.625, 4.51, None),
        (-71.118, 3.19, 1.6968),
        (-47.415, 0.1, None),  # 10
        (72.842, 7.84, 1.5924),
        (-64.805, d12, None),
        (-176.857, 5.89, 1.7725),
        (-43.848, d14, None),
        (-37.951, 1.9, 1.66672),  # 15
        (2809.636, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-9")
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
