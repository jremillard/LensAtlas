"""Camera lens, 10 elements, 152.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (125.086, 10.616, 1.74931),  # 1
    (442.245, 0.25, None),
    (65.984, 9.81, 1.67252),
    (36.141, 12.205, 1.745),
    (104.861, 1.815, None),  # 5
    (221.868, 2.8, 1.69875),
    (46.207, 20.927, None),
    (-78.372, 2.77, 1.74931),
    (-93.697, 0.25, None),
    (94.767, 7.75, 1.745),  # 10
    (-104.131, 2.53, 1.65429),
    (87.238, 1.957, None),
    (280.987, 19.368, 1.80785),
    (-91.07, 10.914, 1.70166),
    (-71.562, 11.206, 1.71686),  # 15
    (-184.989, 84.74, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4494829A/table-1")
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
