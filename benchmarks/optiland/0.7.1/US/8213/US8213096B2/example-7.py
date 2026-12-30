"""Camera lens, 11 elements, 50 mm. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (43.055, 2.82, 1.74949),  # 1
    (125.846, 0.2, None),
    (18.617, 4.49, 1.43875),
    (-930.122, 0.59, None),
    (35.289, 2.33, 1.58913),  # 5
    (45.773, 2.61, None),
    (-279.675, 5.0, 1.72046),
    (10.869, 4.98, None),
    (INF, 5.33, None),
    (-14.762, 2.0, 1.48749),  # 10
    (14.547, 8.3, 1.497),
    (-22.939, 5.17, None),
    (53.232, 2.0, 1.48749),
    (30.445, 6.29, 1.43875),
    (-35.46, 1.0, None),  # 15
    (90.0, 6.06, 1.497),
    (-44.216, 6.95, None),
    (53.978, 5.6, 1.497),
    (-16.502, 1.5, 1.603),
    (66.412, 5.0, None),  # 20
    (INF, 1.0, 1.5168),
    (INF, 11.79, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8213096B2/example-7")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[19:-1])
print(json.dumps(out))
