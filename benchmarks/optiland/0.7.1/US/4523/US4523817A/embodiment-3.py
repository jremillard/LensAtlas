"""Optical disc lens, NA 0.53, 5 lenses with a long working distance. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.6286, 0.3458, 1.76583),  # 1
    (20.7836, 0.3834, None),
    (-1.4538, 0.3811, 1.68438),
    (INF, 0.3952, None),
    (21.095, 0.3811, 1.76583),  # 5
    (-3.227, 0.1153, None),
    (4.1541, 0.3482, 1.76583),
    (-4.3971, 0.0235, None),
    (0.7652, 0.3529, 1.76583),
    (1.4538, 0.42283, None),  # 10
    (INF, 0.2823, 1.51633),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4523817A/embodiment-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["focal_first"] = focal_length(build(ROWS[0:2]))
out["focal_front"] = focal_length(build(ROWS[0:4]))
out["focal_last"] = focal_length(build(ROWS[4:10]))
out["focus_without_disc"] = None  # this program cannot calculate it
print(json.dumps(out))
