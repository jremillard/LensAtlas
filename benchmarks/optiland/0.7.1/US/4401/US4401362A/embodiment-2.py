"""Laser scanning lens, 3 elements, 1 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (-0.1721, 0.0333, 1.72309),  # 1
    (-0.0878, 0.0072, None),
    (-0.0868, 0.0228, 1.72309),
    (-0.2394, 0.0404, None),
    (-12.2004, 0.0469, 1.72309),  # 5
    (-0.4712, 1.150404, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4401362A/embodiment-2")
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
out["front"] = focal_length(build(ROWS[0:4]))
print(json.dumps(out))
