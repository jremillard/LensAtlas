"""Camera lens, 14 elements, 39.84 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (73.918, 11.0, 1.55235),
    (-510.28, 16.0, None),
    (27.982, 8.5, 1.84676),
    (20.684, 5.36, None),  # 5
    (74.989, 2.4, 1.62299),
    (29.427, 7.3, None),
    (-29.64, 2.0, 1.74402),
    (62.643, 3.41, None),
    (INF, 5.5, 1.49702),  # 10
    (-41.269, 0.1, None),
    (334.97, 3.5, 1.74956),
    (109.02, 9.954, None),
    (67.317, 8.0, 1.49702),
    (-58.715, 0.1, None),  # 15
    (35.738, 10.0, 1.80819),
    (45.643, 9.0, None),
    (INF, 9.7, None),
    (-48.001, 3.8, 1.74956),
    (38.404, 9.0, 1.49702),  # 20
    (-57.049, 4.2, None),
    (-258.52, 5.0, 1.72053),
    (39.811, 8.5, 1.49702),
    (-59.566, 0.1, None),
    (93.729, 7.0, 1.60314),  # 25
    (-244.06, 0.1, None),
    (45.643, 4.5, 1.76206),
    (-381.29, 2.138, None),
    (INF, 7.6, None),
    (INF, 33.0, 1.60863),  # 30
    (INF, 13.2, 1.51682),
    (INF, 0.86, None),
    (INF, 1.0, None),
    (INF, 0.000262, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7016120B2/example-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
