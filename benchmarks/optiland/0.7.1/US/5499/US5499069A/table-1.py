"""Camera lens, 10 elements, 18.4 mm, f/5.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.92  # no value depends on it

ROWS = [  # radius, thickness, index
    (-40.7438, 3.485, 1.744),  # 1
    (-23.9369, 1.637, None),
    (-6.722, 3.485, 1.755),
    (17.3937, 2.973, 1.755),
    (-318.046, 1.553, None),  # 5
    (2127.88, 5.376, 1.603),
    (-13.9956, 14.67, None),
    (-57.9599, 8.0, 1.678),
    (-16.0838, 2.5, 1.805),
    (123.972, 7.287, 1.786),  # 10
    (-42.9968, 0.55, None),
    (-275.185, 4.9, 1.575),
    (-65.1231, 0.11, None),
    (131.656, 5.378, 1.575),
    (-140.51, 0.5, None),  # 15
    (52.9247, 5.214, 1.575),
    (510.56, 44.18402, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5499069A/table-1")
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
