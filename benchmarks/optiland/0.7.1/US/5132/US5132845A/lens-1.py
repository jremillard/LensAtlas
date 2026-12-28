"""US5132845A/lens-1: microscope objective, 20 elements, 0.72 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.296

ROWS = [  # radius, thickness, index
    (-46.3291, 0.7, 1.6445),  # 1
    (2.1497, 1.0, None),
    (10.1279, 1.0, 1.80518),
    (-3.6578, 0.704, None),
    (-7.5044, 0.9, 1.74),  # 5
    (1.8339, 2.2, 1.56907),
    (-2.3033, 0.4263, None),
    (-3.9861, 0.8, 1.883),
    (2.8945, 1.7918, None),
    (15.299, 1.8, 1.80518),  # 10
    (-6.9557, 0.7, 1.6516),
    (7.2184, 2.8591, 1.80518),
    (-10.6528, 1.7432, None),
    (20.8852, 0.9, 1.74),
    (7.6484, 1.3977, None),  # 15
    (-12.4038, 0.9, 1.74),
    (5.482, 2.8, 1.56907),
    (-8.7831, 0.183, None),
    (40.9012, 3.6, 1.56907),
    (-9.3151, 1.0, 1.7185),  # 20
    (-3508.1877, 3.1093, 1.56907),
    (-13.2265, 0.3796, None),
    (10.6993, 2.706, 1.56907),
    (87.4608, 1.0, 1.6134),
    (5.8684, 4.0, 1.43875),  # 25
    (-23.6186, 0.1, None),
    (7.5497, 4.5, 1.618),
    (-5.7609, 0.7, 1.6134),
    (-78.3681, 0.1, None),
    (1.9814, 1.6, 1.6779),  # 30
    (2.7308, 0.9, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5132845A/lens-1")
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
