"""Camera lens, 10 elements, 1 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.249, 0.105, 1.691),  # 1
    (1.127, 0.399, None),
    (2.382, 0.263, 1.717),
    (16.5, 0.005, None),
    (1.536, 0.06, 1.713),  # 5
    (0.706, 0.362, None),
    (-5.772, 0.574, 1.669),
    (-0.864, 0.126, 1.805),
    (-1.662, 0.007, None),
    (1.409, 0.059, 1.713),  # 10
    (0.462, 0.077, None),
    (0.743, 0.589, 1.622),
    (-0.716, 0.148, None),
    (-0.815, 0.144, 1.805),
    (2.635, 0.059, None),  # 15
    (-1.482, 0.134, 1.504),
    (-0.545, 0.003, None),
    (-3.803, 0.107, 1.603),
    (-1.064, 1.928, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3864026A/example-1")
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
