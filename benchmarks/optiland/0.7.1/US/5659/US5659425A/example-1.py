"""US5659425A/example-1: microscope objective, 14 elements, 1.8 mm, NA 1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.94

ROWS = [  # radius, thickness, index
    (7.4872, 2.54, 1.80518),  # 1
    (-14.3617, 3.0112, 1.6445),
    (2.6403, 1.3, None),
    (-6.8433, 2.6848, 1.6134),
    (13.9811, 4.9, 1.43875),  # 5
    (-8.1214, 0.2334, None),
    (28.4328, 1.2, 1.6445),
    (6.1286, 5.4, 1.43875),
    (-5.6171, 1.0, None),
    (-5.2036, 1.25, 1.74),  # 10
    (20.6259, 4.8, 1.618),
    (-8.0162, 0.2, None),
    (9.0192, 7.3, 1.43875),
    (-10.1935, 1.2, 1.713),
    (22.9089, 5.32, 1.43875),  # 15
    (-12.675, 0.1997, None),
    (5.8271, 2.45, 1.883),
    (10.9949, 0.1325, None),
    (2.2093, 2.17, 1.883),
    (3.4374, 0.51, 1.7865),  # 20
    (INF, 0.1289, 1.78035),
    (INF, 0.17, 1.7865),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5659425A/example-1")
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
