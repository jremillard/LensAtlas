"""Wide-angle lens, 12 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (159.297, 18.628, 1.6172),  # 1
    (403.963, 0.49, None),
    (128.712, 4.412, 1.7847),
    (52.053, 16.667, None),
    (98.213, 4.412, 1.6968),  # 5
    (50.694, 17.158, None),
    (539.236, 14.706, 1.77279),
    (50.492, 28.923, 1.62588),
    (-78.434, 4.902, 1.59319),
    (-612.769, 0.98, None),  # 10
    (156.869, 16.177, 1.64831),
    (-689.6, 7.353, None),
    (-489.629, 16.177, 1.61266),
    (-79.234, 15.197, None),
    (-102.945, 22.06, 1.77279),  # 15
    (-69.611, 5.392, 1.78472),
    (230.401, 4.412, None),
    (-445.107, 10.295, 1.60311),
    (-82.241, 0.49, None),
    (784.344, 13.726, 1.59319),  # 20
    (-134.003, 188.464184, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690517A/embodiment-6")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
