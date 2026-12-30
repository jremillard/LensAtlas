"""Camera lens, 8 elements, 90 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (85.85, 5.0, 1.678),  # 1
    (INF, 0.234, None),
    (42.15, 14.847, 1.678),
    (95.62, 1.4, None),
    (406.87, 4.2, 1.673),  # 5
    (28.95, 12.635, None),
    (-28.07, 3.0, 1.575),
    (74.74, 7.0, 1.691),
    (-39.95, 0.234, None),
    (200.43, 3.605, 1.678),  # 10
    (-84.63, 0.3, None),
    (-279.43, 15.192, 1.517),
    (-61.78, 7.954, None),
    (-48.45, 3.6, 1.517),
    (-176.73, 40.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3942875A/table-7")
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
