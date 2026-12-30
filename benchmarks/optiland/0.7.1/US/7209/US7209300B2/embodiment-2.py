"""Camera lens, 10 elements, 8.24 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.664  # of the object

ROWS = [  # radius, thickness, index
    (26.321, 1.5, 1.7725),  # 1
    (10.859, 4.42, None),
    (90.564, 4.72, 1.84666),
    (-48.823, 0.34, None),
    (26.887, 1.0, 1.816),  # 5
    (8.758, 5.07, None),
    (34.492, 10.24, 1.8061),
    (-8.732, 1.0, 1.84666),
    (-13.773, 7.88, None),
    (-8.046, 1.0, 1.6727),  # 10
    (204.499, 6.82, 1.7725),
    (-12.533, 0.1, None),
    (193.274, 1.0, 1.84666),
    (17.163, 0.96, None),
    (52.008, 3.26, 1.618),  # 15
    (-23.889, 0.56, None),
    (16.599, 3.65, 1.7725),
    (-149.938, 1.5, None),
    (INF, 0.75, 1.51633),
    (INF, 9.810618, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209300B2/embodiment-2")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
