"""Optical disc lens, NA 0.45, 5 lenses with a long working distance. Optiland 0.7.1.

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
    (2.3949, 0.3067, 1.57219),  # 1
    (INF, 0.1089, None),
    (-1.1944, 0.3378, 1.76583),
    (INF, 0.3844, None),
    (-25.3218, 0.3733, 1.76583),  # 5
    (-1.784, 0.1089, None),
    (2.5657, 0.3244, 1.76583),
    (-17.9823, 0.0222, None),
    (0.9433, 0.3267, 1.76583),
    (1.4895, 0.65811, None),  # 10
    (INF, 0.2667, 1.51633),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4523817A/embodiment-2")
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
