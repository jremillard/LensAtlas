"""CCD camera lens, 5.52 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.28  # no value depends on it

ROWS = [  # radius, thickness, index
    (11.41, 1.3, 1.48749),  # 1
    (4.635, 1.26, None),
    (27.311, 0.8, 1.5168),
    (5.257, 3.25, None),
    (12.625, 2.19, 1.834),  # 5
    (-16.994, 2.01, None),
    (INF, 1.91, None),
    (-16.722, 0.7, 1.84666),
    (10.376, 0.24, None),
    (32.133, 1.94, 1.62041),  # 10
    (-6.825, 0.1, None),
    (9.282, 2.3, 1.58913),
    (-15.452, 0.0, None),
    (INF, 3.46, 1.5168),
    (INF, 5.7602, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715098A/embodiment-2")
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
