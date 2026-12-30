"""Camera lens, 8 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.8, 0.06, 1.623),  # 1
    (0.72, 0.38, None),
    (INF, 0.6, 1.638),
    (-1.8, 0.01, None),
    (1.25, 0.1, 1.744),  # 5
    (0.63, 0.3, None),
    (0.91, 0.29, 1.744),
    (-0.91, 0.35, 1.638),
    (-1.73, 0.135, None),
    (-0.91, 0.07, 1.84),  # 10
    (1.45, 0.06, None),
    (-3.35, 0.165, 1.71),
    (-0.78, 0.002, None),
    (INF, 0.128, 1.758),
    (-1.40126, 1.2614, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-2")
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
