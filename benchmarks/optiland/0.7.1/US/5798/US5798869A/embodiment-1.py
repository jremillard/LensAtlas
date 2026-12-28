"""US5798869A/embodiment-1: microscope objective, 11 elements, 5 mm, NA 1. Optiland 0.7.1.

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
    (-11.23, 5.6, 1.52682),  # 1
    (15.077, 6.9, 1.6175),
    (-25.968, 12.5, None),
    (-188.206, 1.7, 1.52682),
    (18.275, 7.0, 1.43385),  # 5
    (-18.275, 1.7, 1.74),
    (-32.616, 0.2, None),
    (20.151, 6.3, 1.43385),
    (-16.097, 1.5, 1.7552),
    (-55.24, 1.0, None),  # 10
    (17.097, 4.0, 1.49782),
    (-127.147, 0.1, None),
    (8.965, 4.0, 1.49782),
    (16.881, 0.25, None),
    (5.724, 6.0, 1.76684),  # 15
    (1.031, 0.65, 1.5168),
    (INF, 0.1713, 1.51536),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5798869A/embodiment-1")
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
