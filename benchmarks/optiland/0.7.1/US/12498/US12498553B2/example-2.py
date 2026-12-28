"""US12498553B2/example-2: microscope objective, 17 elements, 3.33 mm, NA 1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.4572

ROWS = [  # radius, thickness, index
    (10.482, 6.5, 1.8545),  # 1
    (44.29, 4.84, 1.9165),
    (4.692, 3.11, None),
    (-3.629, 3.15, 1.8548),
    (11.102, 5.77, 1.8503),  # 5
    (-7.95, 0.2, None),
    (-22.698, 0.92, 1.816),
    (18.436, 4.77, 1.4388),
    (-7.928, 0.91, 1.6127),
    (-17.265, 0.2, None),  # 10
    (36.566, 1.3, 1.6638),
    (63.109, 0.2, None),
    (49.451, 5.8, 1.5691),
    (-9.501, 0.9, 1.788),
    (-21.27, 0.2, None),  # 15
    (12.884, 8.64, 1.4339),
    (-15.062, 0.9, 1.6541),
    (39.599, 0.2, None),
    (11.149, 6.84, 1.4388),
    (-17.298, 0.93, 1.6127),  # 20
    (-80.0, 0.2, None),
    (13.1, 2.73, 1.5932),
    (53.55, 0.2, None),
    (3.49, 3.98, 1.9538),
    (1.801, 0.48, 1.5182),  # 25
    (INF, 0.05, 1.5148),
    (INF, 0.17, 1.5244),
    (INF, 0.1, 1.5148),
    (INF, -0.0031, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12498553B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
