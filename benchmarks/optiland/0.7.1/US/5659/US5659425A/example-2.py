"""US5659425A/example-2: microscope objective, 14 elements, 1.8 mm, NA 1.65. Optiland 0.7.1.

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
    (5.1322, 2.54, 1.80518),  # 1
    (-93.163, 1.7556, 1.74),
    (2.5688, 1.3, None),
    (-7.4439, 1.0, 1.6134),
    (3.0588, 4.9, 1.43875),  # 5
    (-9.2718, 0.2334, None),
    (26.5678, 1.2, 1.6445),
    (6.5046, 5.4, 1.43875),
    (-5.473, 0.9, None),
    (-6.2427, 1.25, 1.74),  # 10
    (11.6721, 4.8, 1.618),
    (-8.8086, 0.2, None),
    (10.1436, 7.3, 1.43875),
    (-10.0151, 1.2, 1.713),
    (126.3986, 5.32, 1.43875),  # 15
    (-11.5611, 0.1997, None),
    (5.1439, 2.45, 1.883),
    (7.6704, 0.1325, None),
    (2.2069, 2.17, 1.883),
    (3.5, 0.51, 1.7865),  # 20
    (INF, 0.1289, 1.78035),
    (INF, 0.17, 1.7865),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5659425A/example-2")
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
