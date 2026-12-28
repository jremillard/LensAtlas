"""US5798869A/embodiment-2: microscope objective, 12 elements, 5 mm, NA 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10

ROWS = [  # radius, thickness, index
    (-11.319, 5.0, 1.56384),  # 1
    (16.587, 6.0, 1.68893),
    (-27.454, 12.4, None),
    (-317.805, 1.85, 1.60342),
    (17.27, 6.75, 1.43385),  # 5
    (-13.468, 1.35, 1.60342),
    (-42.87, 0.15, None),
    (28.32, 6.3, 1.43385),
    (-14.419, 1.55, 1.57501),
    (-29.557, 0.1, None),  # 10
    (17.763, 6.5, 1.43385),
    (-27.021, 1.5, 1.62004),
    (-105.261, 0.15, None),
    (8.533, 4.0, 1.43385),
    (24.966, 0.25, None),  # 15
    (5.477, 6.0, 1.77073),
    (1.031, 0.65, 1.51823),
    (INF, 0.1713, 1.51536),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5798869A/embodiment-2")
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
