"""Zoom lens, 15 elements, 392.65 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (213.406, 17.49, 1.5927),  # 1
    (-744.182, 32.02, None),
    (115.001, 23.0, 1.43387),
    (-356.27, 0.31, None),
    (-347.207, 3.8, 1.7876),  # 5
    (211.329, 10.0, None),
    (91.746, 13.57, 1.43387),
    (899.717, 1.0, None),
    (69.524, 6.0, 1.48749),
    (50.681, 25.39, None),  # 10
    (-617.793, 6.74, 1.92286),
    (-110.542, 2.6, 1.8217),
    (111.977, 67.17, None),
    (INF, 10.0, None),
    (85.641, 5.67, 1.7443),  # 15
    (1871.71, 2.05, 1.82693),
    (-2324.897, 10.16, None),
    (87.907, 2.92, 1.90335),
    (1264.786, 1.71, 1.66155),
    (44.216, 3.73, None),  # 20
    (-195.875, 1.63, 1.90207),
    (73.612, 10.63, None),
    (100.684, 5.04, 1.56472),
    (11254.788, 19.98, None),
    (114.866, 9.34, 1.735),  # 25
    (-71.428, 1.91, 1.87317),
    (-251.303, 8.98, None),
    (INF, 2.2, 1.51633),
    (INF, 63.03, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9946065B2/example-1")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[26:-1])
print(json.dumps(out))
