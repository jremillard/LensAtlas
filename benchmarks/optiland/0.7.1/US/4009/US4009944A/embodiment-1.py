"""Camera lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (269.94, 16.33, 1.8061),  # 1
    (787.86, 0.41, None),
    (103.54, 6.12, 1.734),
    (46.49, 27.11, None),
    (147.79, 4.98, 1.7859),  # 5
    (48.09, 15.68, 1.71736),
    (123.7, 0.98, None),
    (80.02, 4.82, 1.7859),
    (55.52, 17.72, None),
    (133.6, 49.48, 1.757),  # 10
    (-53.07, 6.12, 1.54072),
    (-176.35, 7.47, None),
    (-144.49, 7.35, 1.80518),
    (178.09, 8.61, None),
    (-457.68, 14.92, 1.618),  # 15
    (-82.64, 0.73, None),
    (571.54, 19.03, 1.56873),
    (-123.54, 161.726631, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4009944A/embodiment-1")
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
