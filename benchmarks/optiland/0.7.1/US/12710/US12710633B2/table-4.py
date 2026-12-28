"""US12710633B2/table-4: microscope objective, 13 elements, 20 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 32

ROWS = [  # radius, thickness, index
    (26.238, 5.52, 1.8503),  # 1
    (84.972, 1.76, None),
    (34.136, 3.95, 1.4875),
    (-198.283, 1.9, 1.673),
    (15.554, 8.88, None),  # 5
    (-18.717, 3.3, 1.6127),
    (613.951, 5.0, 1.5932),
    (-33.912, 0.8, None),
    (-35.211, 1.9, 1.553),
    (30.538, 9.67, 1.4343),  # 10
    (-27.884, 0.5, None),
    (44.014, 8.0, 1.4978),
    (-77.838, 0.5, None),
    (24.935, 10.04, 1.4343),
    (-505.411, 3.13, 1.553),  # 15
    (13.531, 6.93, 1.456),
    (437.617, 0.2, None),
    (12.62, 9.45, 1.5932),
    (50.864, 0.2, None),
    (21.308, 6.84, 1.7283),  # 20
    (9.267, 1.22, None),
    (INF, 0.17, 1.52),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12710633B2/table-4")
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
