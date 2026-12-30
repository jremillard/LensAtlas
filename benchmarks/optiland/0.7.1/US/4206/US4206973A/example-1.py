"""Wide-angle lens, 9 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (187.845, 14.98, 1.6031),  # 1
    (771.918, 0.61, None),
    (166.237, 5.31, 1.62004),
    (44.714, 18.82, None),
    (174.208, 7.55, 1.63636),  # 5
    (583.384, 6.12, None),
    (559.282, 3.27, 1.62299),
    (50.794, 10.0, None),
    (89.876, 44.33, 1.7552),
    (-392.261, 8.16, None),  # 10
    (403.404, 21.63, 1.6935),
    (-76.404, 5.06, None),
    (-83.343, 4.73, 1.80518),
    (159.769, 3.8, None),
    (-320.816, 10.78, 1.6968),  # 15
    (-69.38, 0.61, None),
    (-447.604, 8.65, 1.6968),
    (-126.982, 151.5, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4206973A/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_b"] = focal_length(build(ROWS[0:8]))
out["f_a"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
