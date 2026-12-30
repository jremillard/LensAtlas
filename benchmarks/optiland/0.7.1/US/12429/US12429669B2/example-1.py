"""Wide-angle lens, 9 elements, 3.07 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.15  # no value depends on it

ROWS = [  # radius, thickness, index
    (27.841, 1.5, 1.97852),  # 1
    (12.152, 10.68, None),
    (750.045, 0.98, 1.879),
    (11.02, 20.94, None),
    (INF, 10.1, 2.00087),  # 5
    (INF, 1.5, None),
    (-176.024, 2.7, 1.61323),
    (-22.709, 2.38, None),
    (19.994, 0.5, 1.88604),
    (5.494, 2.15, 1.78146),  # 10
    (14.778, 2.05, None),
    (INF, 2.55, None),
    (INF, 10.44, 2.00174),
    (INF, 1.0, None),
    (15.049, 4.55, 1.49438),  # 15
    (-8.374, 0.8, 1.89998),
    (-12.286, 2.48, None),
    (14.185, 0.8, 1.99681),
    (7.624, 4.03, 1.49552),
    (750.0, 17.46, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12429669B2/example-1")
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
