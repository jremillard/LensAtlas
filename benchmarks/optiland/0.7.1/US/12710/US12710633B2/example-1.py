"""US12710633B2/example-1: microscope objective, 13 elements, 20 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 30

ROWS = [  # radius, thickness, index
    (25.735, 5.51, 1.8503),  # 1
    (81.976, 1.19, None),
    (32.52, 4.74, 1.4875),
    (-180.493, 1.6, 1.673),
    (14.702, 8.7, None),  # 5
    (-17.005, 2.49, 1.6127),
    (-140.892, 5.68, 1.5932),
    (-32.223, 0.8, None),
    (-35.321, 1.87, 1.553),
    (33.618, 9.2, 1.4343),  # 10
    (-25.941, 0.5, None),
    (44.093, 8.0, 1.4978),
    (-68.673, 0.5, None),
    (26.16, 8.47, 1.4343),
    (-86.281, 2.38, 1.553),  # 15
    (14.527, 7.73, 1.456),
    (621.234, 0.2, None),
    (14.062, 9.72, 1.5932),
    (72.385, 0.2, None),
    (20.308, 7.36, 1.7283),  # 20
    (9.455, 1.7, None),
    (INF, 0.17, 1.52),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12710633B2/example-1")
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
out["fg1"] = value(build(ROWS[8:21]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:8]).paraxial.f2())
print(json.dumps(out))
