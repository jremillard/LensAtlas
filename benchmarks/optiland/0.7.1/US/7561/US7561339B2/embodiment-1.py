"""US7561339B2/embodiment-1: stereo microscope objective, 8 elements, 50 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here
EPD = 2.5009

ROWS = [  # radius, thickness, index
    (-39.2423, 5.8, 1.65803),  # 1
    (258.513, 8.9, 1.791789),
    (-95.0314, 0.92221, None),
    (294.273, 11.5, 1.49845),
    (-73.9179, 0.15, None),  # 5
    (386.817, 6.6, 1.61664),
    (51.9582, 17.9, 1.49845),
    (-131.4635, 0.15, None),
    (81.166, 17.25, 1.49845),
    (-69.2826, 7.5, 1.677629),  # 10
    (515.789, 10.5, None),
    (39.2423, 13.1, 1.53019),
    (334.943, 31.99693, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7561339B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
