"""Camera lens, 7 elements, 1 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.003, 0.11, 1.51633),  # 1
    (1.686, 0.62, None),
    (4.449, 0.34, 1.71735),
    (-7.878, 0.03, None),
    (2.336, 0.11, 1.58913),  # 5
    (0.78, 0.91, None),
    (INF, 0.57, None),
    (-7.553, 0.91, 1.743),
    (-1.821, 0.17, None),
    (INF, 0.45, None),  # 10
    (-21.581, 0.11, 1.80517),
    (1.178, 0.8, 1.744),
    (-3.715, 0.11, None),
    (2.29, 0.4, 1.713),
    (51.572, 0.0, None),  # 15
    (INF, 0.23, 1.51633),
    (INF, 1.5, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549344B2/example-2")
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
