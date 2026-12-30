"""Lens with several focus positions, 8 elements, 128.77 to 127.97 mm, f/2.8. Optiland 0.7.1.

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
    1: (21.45, 2.45, 58.929639),
    2: (4.13, 4.51, 74.195543),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (88.476, 7.87, 1.5924),  # 1
        (4220.69, 0.1, None),
        (60.165, 7.09, 1.5924),
        (185.748, 3.01, None),
        (748.715, 3.69, 1.63636),  # 5
        (66.377, 23.3, None),
        (-53.236, 1.92, 1.54814),
        (66.111, 4.64, None),
        (-71.475, 2.92, 1.7725),
        (-51.87, 0.1, None),  # 10
        (72.466, 8.0, 1.618),
        (-70.418, d12, None),
        (-142.507, 5.75, 1.7725),
        (-42.693, d14, None),
        (-37.631, 1.9, 1.66672),  # 15
        (-656.041, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-7")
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
