"""Camera lens, 3 elements, 109.6 mm, f/13.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 186.3  # of the object

ROWS = [  # radius, thickness, index
    (INF, 3.8011, 1.51633),  # 1
    (INF, 3.0409, None),
    (INF, 4.2572, 1.51633),
    (INF, 6.3858, None),
    (49.9445, 6.0817, 1.72916),  # 5
    (-927.8329, 12.6956, None),
    (-54.7475, 2.1286, 1.6727),
    (54.7475, 1.5204, None),
    (INF, 11.1751, None),
    (927.8329, 6.0817, 1.72916),  # 10
    (-49.9445, 3.0409, None),
    (INF, 189.368, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5001510A/embodiment-4")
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
