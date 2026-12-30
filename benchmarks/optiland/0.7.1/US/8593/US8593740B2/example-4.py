"""Camera lens, 11 elements, 50.709 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (51.852, 9.68, 1.83481),  # 1
    (26.581, 3.83, None),
    (56.498, 4.31, 1.84666),
    (22.887, 7.76, None),
    (89.771, 8.68, 1.70154),  # 5
    (-38.728, 9.67, 1.48749),
    (35.91, 10.0, 1.6935),
    (183.36, 2.91, None),
    (-60.124, 4.08, 1.62041),
    (-28.18, 12.1, None),  # 10
    (INF, 7.91, None),
    (29.271, 4.99, 1.84666),
    (36.134, 6.74, None),
    (-357.31, 1.3, 1.69895),
    (24.245, 13.0, 1.497),  # 15
    (-18.299, 1.59, 1.7),
    (-38.147, 0.2, None),
    (-98.268, 2.7, 1.83481),
    (-59.786, 61.47671, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8593740B2/example-4")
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
