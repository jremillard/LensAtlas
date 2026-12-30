"""Zoom lens, 23 elements, 22.003 to 215.976 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d41
    1: (0.8281, 63.25, 1.5, 11.73),
    2: (46.6361, 11.4169, 7.5281, 11.73),
    3: (60.5777, 3.4896, 1.5138, 11.73),
}


def rows(d6, d11, d14, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (172.36, 4.0, 1.80518),  # 1
        (77.73, 1.2, None),
        (78.88, 17.0, 1.60311),
        (-350.23, 0.2, None),
        (74.78, 10.25, 1.60311),  # 5
        (280.66, d6, None),
        (138.98, 1.5, 1.713),
        (25.29, 8.42, None),
        (-35.7, 1.5, 1.713),
        (27.17, 5.0, 1.80518),  # 10
        (235.35, d11, None),
        (-38.58, 1.25, 1.7725),
        (50.59, 4.0, 1.80518),
        (-1267.41, d14, None),
        (INF, 2.5, None),  # 15
        (-116.08, 8.09, 1.53256),
        (-20.88, 0.91, None),
        (-20.12, 1.5, 1.8061),
        (-41.33, 0.3, None),
        (95.48, 8.32, 1.60311),  # 20
        (-143.6, 0.4, None),
        (60.42, 6.63, 1.55963),
        (-196.47, 0.3, None),
        (37.42, 1.8, 1.7552),
        (20.25, 12.27, 1.6968),  # 25
        (-179.84, 3.27, None),
        (-93.03, 1.2, 1.7725),
        (19.23, 3.33, 1.80518),
        (24.07, 7.0, None),
        (-479.37, 6.34, 1.48749),  # 30
        (-79.47, 0.3, None),
        (235.35, 2.1, 1.834),
        (57.57, 10.79, 1.64),
        (-132.69, 0.3, None),
        (140.85, 11.64, 1.48749),  # 35
        (-43.22, 2.0, 1.7495),
        (-350.23, 0.3, None),
        (56.82, 6.94, 1.48749),
        (2040.02, 3.0, None),
        (INF, 65.0, 1.51633),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4146305A/fig-9")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_a"] = focal_length(build(table[21:29]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
