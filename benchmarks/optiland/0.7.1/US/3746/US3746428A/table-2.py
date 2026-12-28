"""US3746428A/table-2: oil immersion microscope objective, 13 elements, 1.8277 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 4.7517

ROWS = [  # radius, thickness, index
    (32.935, 1.955, 1.78446),  # 1
    (-6.21, 2.088, 1.78833),
    (8.13, 9.237, None),
    (9.492, 2.0, 1.68049),
    (7.135, 3.18, 1.43381),  # 5
    (-14.55, 0.026, None),
    (-46.906, 1.0, 1.68049),
    (6.356, 3.031, 1.43381),
    (-57.211, 0.311, None),
    (11.897, 3.675, 1.43381),  # 10
    (-5.01, 1.0, 1.68049),
    (735.132, 0.031, None),
    (13.178, 3.561, 1.43381),
    (-5.277, 1.0, 1.64316),
    (-7.25, 0.3, None),  # 15
    (6.077, 1.95, 1.78833),
    (11.688, 0.02, None),
    (2.606, 2.944, 1.80264),
    (1.653, 0.53, 1.517),
    (INF, 0.32, 1.515),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3746428A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
