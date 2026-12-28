"""US3700311A/lens-1: microscope objective, 14 elements, 1.8277 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.75202

ROWS = [  # radius, thickness, index
    (7.675, 2.5, 1.78446),  # 1
    (-7.675, 1.0, 1.78833),
    (3.376, 1.796, None),
    (-4.8, 4.2, 1.72029),
    (-10.831, 0.1, None),  # 5
    (10.831, 1.2, 1.66983),
    (10.831, 3.8, 1.43381),
    (-10.831, 0.1, None),
    (-26.265, 1.2, 1.72029),
    (10.831, 4.3, 1.43381),  # 10
    (-9.3, 0.1, None),
    (13.452, 4.1, 1.43381),
    (-6.925, 1.2, 1.65002),
    (22.77, 0.1, None),
    (7.675, 4.7, 1.43381),  # 15
    (-7.675, 1.2, 1.72029),
    (-14.49, 0.3, None),
    (6.18, 2.04, 1.78833),
    (11.187, 0.02, None),
    (2.788, 2.92, 1.96028),  # 20
    (1.6535, 0.53, 1.517),
    (INF, 0.37005, 1.515),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3700311A/lens-1")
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
