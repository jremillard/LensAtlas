"""Camera lens, 13 elements, 17.34 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.87  # no value depends on it

ROWS = [  # radius, thickness, index
    (35.647, 2.5, 1.804),  # 1
    (20.288, 6.11, None),
    (41.245, 2.5, 1.804),
    (20.88, 5.94, None),
    (39.486, 5.53, 1.834),  # 5
    (-105.466, 0.1, None),
    (29.517, 1.5, 1.62),
    (11.158, 3.63, None),
    (97.566, 1.2, 1.804),
    (19.393, 12.61, 1.487),  # 10
    (-14.625, 1.02, None),
    (-20.31, 1.2, 1.64),
    (13.872, 4.27, 1.62),
    (-48.039, 2.73, None),
    (31.169, 7.98, 1.613),  # 15
    (-52.351, 6.8, 1.805),
    (52.273, 1.1, None),
    (-56.801, 1.2, 1.805),
    (32.257, 4.9, 1.569),
    (-19.412, 0.1, None),  # 20
    (167.539, 3.29, 1.804),
    (-39.382, 39.62, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4116536A/table-iii")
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
