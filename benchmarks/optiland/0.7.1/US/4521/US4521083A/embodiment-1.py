"""US4521083A/embodiment-1: microscope objective, 10 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (-0.809, 0.4448, 1.53172),  # 1
    (24.911, 0.278, 1.78472),
    (-1.18, 0.1101, None),
    (0.65, 0.3558, 1.497),
    (-19.856, 0.1001, 1.68893),  # 5
    (0.505, 0.4003, None),
    (-0.5, 0.1001, 1.71736),
    (2.582, 0.4337, 1.497),
    (-0.79, 0.0111, None),
    (2.075, 0.2113, 1.6968),  # 10
    (1.277, 0.5449, 1.497),
    (-1.442, 0.0167, None),
    (1.639, 0.2446, 1.497),
    (22.781, 0.0111, None),
    (1.134, 0.1668, 1.5927),  # 15
    (1.74, 1.334, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4521083A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
