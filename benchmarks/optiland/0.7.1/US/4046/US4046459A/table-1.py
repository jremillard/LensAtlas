"""Camera lens, 7 elements, 1 mm, f/2.8. Optiland 0.7.1.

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
    (1.1726, 0.0632, 1.61117),  # 1
    (0.5675, 0.229, None),
    (1.9078, 0.0526, 1.56965),
    (0.684, 0.1909, None),
    (1.8065, 0.1053, 1.7495),  # 5
    (13.2025, 0.151, None),
    (1.1998, 0.4009, 1.713),
    (-1.3263, 0.2315, None),
    (-0.7066, 0.0351, 1.76182),
    (1.7226, 0.0386, None),  # 10
    (-3.0411, 0.1088, 1.7725),
    (-0.6435, 0.007, None),
    (-4.612, 0.0912, 1.7725),
    (-1.2212, 1.280775, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4046459A/table-1")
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
