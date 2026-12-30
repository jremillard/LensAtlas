"""Zoom lens, 11 elements, 100 to 190.975 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d9, d20
    1: (91.4175, 121.592854),
    2: (39.3864, 147.365915),
    3: (0.3654, 184.264438),
}


def rows(d9, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (186.079, 18.6, 1.60311),  # 1
        (8785.22, 3.9, None),
        (847.055, 4.2, 1.6935),
        (66.572, 18.9, None),
        (562.782, 4.2, 1.713),  # 5
        (128.685, 16.0, None),
        (97.596, 16.7, 1.59507),
        (6520.952, 2.5, 1.58913),
        (239.914, d9, None),
        (274.822, 9.7, 1.62041),  # 10
        (-245.372, 2.8, 1.80518),
        (-527.7, 0.3, None),
        (78.69, 13.6, 1.51454),
        (776.541, 0.3, None),
        (53.662, 12.5, 1.51823),  # 15
        (98.753, 11.4, None),
        (556.455, 3.6, 1.80518),
        (46.886, 14.4, None),
        (157.306, 10.5, 1.66446),
        (-157.664, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4169660A/embodiment-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
