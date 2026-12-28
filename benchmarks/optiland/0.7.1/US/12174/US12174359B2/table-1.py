"""US12174359B2/table-1: microscope objective, 9 elements, 10 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 15

ROWS = [  # radius, thickness, index
    (19.67, 1.01, 1.6968),  # 1
    (8.415, 6.339, 1.7686),
    (13.143, 7.313, None),
    (-8.913, 1.787, 1.7434),
    (24.58, 5.533, 1.5945),  # 5
    (-15.645, 0.298, None),
    (39.809, 6.325, 1.4399),
    (-18.171, 0.994, None),
    (21.91, 7.462, 1.4399),
    (-15.962, 1.01, 1.694),  # 10
    (INF, 0.429, None),
    (15.732, 11.629, 1.4399),
    (-53.084, 0.185, None),
    (9.173, 8.18, 1.8882),
    (6.492, 1.485, None),  # 15
    (INF, 0.17, 1.5256),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12174359B2/table-1")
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
