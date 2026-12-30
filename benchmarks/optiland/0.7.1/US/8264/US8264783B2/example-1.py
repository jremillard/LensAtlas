"""Wide-angle lens, 6 elements, 1.56 mm, 163 degrees, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.078  # no value depends on it

ROWS = [  # radius, thickness, index
    (7.907, 0.7, 1.816),  # 1
    (2.697, 1.733, None),
    (4.546, 0.7, 1.618),
    (1.98, 1.697, None),
    (2.399, 0.66, 1.755),  # 5
    (1.94, 0.424, None),
    (INF, 0.0, None),
    (5.674, 3.279, 1.755),
    (-3.2, 0.03, None),
    (6.407, 2.4, 1.729),  # 10
    (-2.414, 0.6, 1.922),
    (-12.359, 1.615, None),
    (INF, 0.85, 1.5168),
    (INF, 0.154, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8264783B2/example-1")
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
