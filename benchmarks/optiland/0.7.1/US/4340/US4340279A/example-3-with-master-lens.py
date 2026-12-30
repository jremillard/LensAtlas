"""Camera lens with rear attachment, 15 elements, 103.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (36.507, 6.6, 1.62041),  # 1
    (188.701, 0.15, None),
    (26.228, 4.49, 1.6935),
    (46.022, 0.72, None),
    (59.856, 4.49, 1.58215),  # 5
    (14.933, 16.82, None),
    (-15.0878, 1.03, 1.7552),
    (763.68, 5.99, 1.6935),
    (-24.804, 0.15, None),
    (-74.82, 4.59, 1.8061),  # 10
    (-25.8206, 0.15, None),
    (107.328, 3.1, 1.6935),
    (-133.878, 1.0, None),
    (57.991, 1.3, 1.6968),
    (17.663, 1.57, None),  # 15
    (25.897, 6.6, 1.5927),
    (-38.287, 3.14, None),
    (-35.898, 1.5, 1.7859),
    (23.873, 6.0, 1.56732),
    (-32.077, 1.5, 1.8061),  # 20
    (81.497, 5.0, 1.56732),
    (433.12, 2.67, None),
    (272.089, 9.9, 1.51633),
    (-21.501, 0.15, None),
    (-111.406, 1.5, 1.8061),  # 25
    (135.806, 40.0822, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4340279A/example-3-with-master-lens")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_att"] = focal_length(build(ROWS[13:26]))
print(json.dumps(out))
