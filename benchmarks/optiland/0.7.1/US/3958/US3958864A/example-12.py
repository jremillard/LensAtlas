"""Camera lens, 9 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.66056, 0.055207, 1.63854),  # 1
    (0.74984, 0.383671, None),
    (-2.25474, 0.412143, 1.66446),
    (-1.59625, 0.001736, None),
    (1.05161, 0.079859, 1.744),  # 5
    (0.72856, 0.246869, None),
    (1.10591, 0.312492, 1.744),
    (-0.75526, 0.238189, 1.60562),
    (5.66375, 0.173607, None),
    (4.69746, 0.207287, 1.72),  # 10
    (-1.4642, 0.06111, None),
    (-0.89762, 0.269785, 1.80518),
    (1.67871, 0.071526, None),
    (-4.37108, 0.099998, 1.713),
    (-1.0823, 0.003472, None),  # 15
    (-25.2987, 0.105206, 1.78831),
    (-1.25886, 1.2687, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-12")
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
