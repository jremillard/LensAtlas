"""Lens with several focus positions, 9 elements, 123.03 to 104.4 mm, f/4 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17
    1: (INF, 2.5, 76.01809),
    2: (166.5173, 50.61, 86.5174),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (65.462, 5.43, 1.7859),  # 1
        (189.22, 4.65, None),
        (30.428, 5.48, 1.618),
        (49.668, 2.1, 1.54072),
        (19.504, 16.54, None),  # 5
        (-759.144, 3.64, 1.49424),
        (-41.767, 2.68, None),
        (-23.973, 3.8, 1.64769),
        (1145.602, 8.3, 1.7327),
        (-28.138, 1.5, None),  # 10
        (INF, d11, None),
        (287.236, 2.1, 1.7725),
        (55.05, 2.88, None),
        (668.032, 2.3, 1.6351),
        (138.638, 18.14, None),  # 15
        (98.991, 5.0, 1.7859),
        (-476.661, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091903A/embodiment-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
