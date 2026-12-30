"""Camera lens, 8 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (92.5, 3.95, 1.51633),  # 1
    (57.275, 9.52, None),
    (132.25, 5.32, 1.6935),
    (55.875, 9.42, None),
    (167.5, 7.5, 1.834),  # 5
    (1537.5, 2.5, None),
    (69.06, 26.5, 1.7859),
    (-178.523, 9.27, None),
    (-149.5, 9.0, 1.76182),
    (68.25, 9.67, None),  # 10
    (-159.375, 5.0, 1.74077),
    (80.75, 19.2, 1.8061),
    (-79.5, 3.75, None),
    (-951.448, 8.75, 1.7859),
    (-111.275, 96.51888, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3938882A/example-1")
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
out["f_a"] = focal_length(build(ROWS[0:4]))
out["f_b"] = focal_length(build(ROWS[0:8]))
print(json.dumps(out))
