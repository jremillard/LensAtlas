"""Zoom lens, 13 elements, 67 to 194 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d23
    1: (1.225, 36.487, 12.025, 44.12),
    2: (23.88, 23.179, 2.679, 44.12),
    3: (37.188, 0.524, 12.025, 44.12),
}


def rows(d5, d12, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (126.289, 2.2, 1.78472),  # 1
        (57.106, 6.3, 1.6228),
        (1616.56, 0.15, None),
        (85.153, 4.4, 1.6228),
        (-2726.243, d5, None),  # 5
        (-201.941, 1.48, 1.734),
        (23.917, 3.2, 1.78472),
        (36.601, 4.5, None),
        (-57.526, 1.48, 1.72),
        (93.55, 0.65, None),  # 10
        (67.273, 3.0, 1.78472),
        (-886.652, d12, None),
        (128.789, 5.95, 1.51823),
        (-31.218, 1.59, 1.78472),
        (-53.43, d15, None),  # 15
        (35.564, 4.4, 1.62012),
        (-1685.808, 1.9, None),
        (-315.291, 1.96, 1.78472),
        (156.572, 46.57, None),
        (-20.109, 1.96, 1.7725),  # 20
        (-35.524, 0.29, None),
        (125.208, 4.0, 1.53172),
        (-86.763, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4504125A/embodiment-3")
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
