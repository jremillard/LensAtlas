"""Camera lens, 11 elements, 1 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.30888, 0.146023, 1.63854),  # 1
    (1.67033, 0.345755, None),
    (39.89615, 0.236994, 1.6727),
    (-4.54148, 0.201411, None),
    (1.97097, 0.533739, 1.744),  # 5
    (0.77345, 0.832498, None),
    (-0.91924, 0.612625, 1.62299),
    (-1.35576, 0.068815, None),
    (3.8211, 0.281975, 1.62299),
    (-3.60727, 0.003357, None),  # 10
    (1.73153, 0.238336, 1.65844),
    (4.47636, 0.335685, None),
    (2.35943, 0.146023, 1.7847),
    (1.18252, 0.218195, None),
    (11.57274, 0.092313, 1.80518),  # 15
    (1.42579, 0.302116, 1.48749),
    (-3.05708, 0.003357, None),
    (1.86073, 0.194697, 1.65844),
    (-12.08331, 0.003357, None),
    (4.1061, 0.162807, 1.62299),  # 20
    (-47.41549, 1.4095, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-4")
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
