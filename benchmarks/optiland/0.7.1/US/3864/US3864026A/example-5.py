"""Camera lens, 12 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.472, 0.205, 1.623),  # 1
    (1.778, 0.932, None),
    (4.039, 0.139, 1.691),
    (1.804, 0.656, None),
    (10.15, 0.342, 1.785),  # 5
    (-9.043, 0.008, None),
    (2.859, 0.168, 1.713),
    (1.277, 0.457, None),
    (2.423, 0.915, 1.713),
    (-1.324, 0.223, 1.564),  # 10
    (-3.813, 0.004, None),
    (1.74, 0.048, 1.788),
    (0.501, 0.223, None),
    (1.715, 0.368, 1.785),
    (-8.66, 0.049, None),  # 15
    (INF, 0.053, 1.522),
    (INF, 0.047, None),
    (-58.72, 0.177, 1.465),
    (-0.713, 0.106, None),
    (-1.551, 0.51, 1.785),  # 20
    (2.304, 0.079, None),
    (-2.604, 0.165, 1.465),
    (-0.824, 0.004, None),
    (13.34, 0.182, 1.465),
    (-1.443, 2.357, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3864026A/example-5")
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
