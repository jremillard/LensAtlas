"""Camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.736, 0.163, 1.697),  # 1
    (7.514, 0.004, None),
    (1.517, 0.082, 1.697),
    (0.44, 0.221, None),
    (1.288, 0.061, 1.487),  # 5
    (0.652, 0.151, None),
    (0.866, 0.193, 1.744),
    (12.092, 0.132, None),
    (5.954, 0.193, 1.651),
    (-0.725, 0.049, None),  # 10
    (-0.646, 0.097, 1.805),
    (1.889, 0.067, None),
    (-1.917, 0.169, 1.686),
    (-0.661, 0.004, None),
    (4.018, 0.166, 1.64),  # 15
    (-1.432, 1.394182, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258980A/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
