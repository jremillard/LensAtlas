"""Lens with several focus positions, 8 elements, 85 to 84.38 mm, f/2.9. Optiland 0.7.1.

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
    1: (13.55, 2.99, 40.267756),
    2: (4.97, 5.44, 46.393785),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (43.183, 5.49, 1.5924),  # 1
        (159.905, 0.1, None),
        (39.991, 4.01, 1.5924),
        (128.469, 0.84, None),
        (464.265, 1.5, 1.63636),  # 5
        (48.223, 10.52, None),
        (-42.737, 1.57, 1.54814),
        (40.0, 3.47, None),
        (-62.096, 2.27, 1.7725),
        (-41.822, 0.1, None),  # 10
        (45.031, 7.0, 1.618),
        (-51.971, d12, None),
        (-57.503, 3.55, 1.7725),
        (-30.612, d14, None),
        (-25.303, 1.5, 1.66672),  # 15
        (-128.427, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-1")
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
