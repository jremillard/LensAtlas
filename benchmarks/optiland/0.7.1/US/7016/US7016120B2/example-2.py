"""Camera lens, 15 elements, 20.1 mm. Optiland 0.7.1.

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
    (139.24, 6.3, 1.69104),
    (-530.88, 7.5, None),
    (60.866, 2.8, 1.54817),
    (25.667, 10.0, None),  # 5
    (82.343, 2.75, 1.48751),
    (20.388, 10.0, 1.80527),
    (30.505, 12.83, None),
    (-29.854, 2.6, 1.80527),
    (-392.42, 4.002, None),  # 10
    (-83.536, 8.95, 1.48751),
    (-47.657, 0.25, None),
    (87.852, 8.2, 1.71304),
    (-49.403, 2.6, 1.67277),
    (33.497, 6.63, None),  # 15
    (57.461, 5.5, 1.78481),
    (-128.64, 18.588, None),
    (INF, 20.39, None),
    (-51.955, 2.6, 1.69104),
    (165.48, 7.0, 1.49702),  # 20
    (-35.227, 0.8, None),
    (1295.7, 3.3, 1.74956),
    (52.708, 6.4, 1.49702),
    (-89.125, 0.3, None),
    (58.294, 6.4, 1.49702),  # 25
    (-137.25, 0.15, None),
    (37.314, 5.0, 1.51682),
    (139.24, 1.7, None),
    (INF, 7.6, None),
    (INF, 33.0, 1.60863),  # 30
    (INF, 13.2, 1.51682),
    (INF, 0.86, None),
    (INF, 1.0, None),
    (INF, 0.011799, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7016120B2/example-2")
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
