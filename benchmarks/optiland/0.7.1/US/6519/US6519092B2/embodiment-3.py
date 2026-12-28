"""US6519092B2/embodiment-3: microscope objective, 16 elements, 2 mm, NA 1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.6

ROWS = [  # radius, thickness, index
    (8.031, 2.083, 1.80518),  # 1
    (25.968, 6.144, 1.8044),
    (2.929, 2.2, None),
    (-3.45, 7.864, 1.52682),
    (50.0, 4.808, 1.49782),  # 5
    (-7.829, 0.15, None),
    (-15.158, 1.0, 1.61266),
    (19.332, 6.3, 1.43385),
    (-10.443, 1.5, 1.788),
    (-13.523, 0.15, None),  # 10
    (35.703, 6.881, 1.43385),
    (-12.121, 1.1, 1.61266),
    (-31.346, 0.15, None),
    (13.67, 8.992, 1.43385),
    (-15.899, 1.0, 1.61266),  # 15
    (65.351, 0.15, None),
    (11.111, 5.256, 1.49782),
    (447.839, 1.0, 1.52682),
    (20.366, 0.1, None),
    (6.773, 3.446, 1.603),  # 20
    (13.302, 0.1, None),
    (3.212, 3.206, 2.02204),
    (1.113, 0.6, 1.80411),
    (INF, 0.15, 1.80914),
    (INF, 0.17, 1.80411),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6519092B2/embodiment-3")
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
