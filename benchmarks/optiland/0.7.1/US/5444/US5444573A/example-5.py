"""US5444573A/example-5: microscope objective, 10 elements, 4.5 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.1

ROWS = [  # radius, thickness, index
    (-7.0879, 1.25, 1.50378),  # 1
    (88.634, 3.3857, 1.59551),
    (-9.7733, 15.9097, None),
    (-130.8197, 3.0, 1.43389),
    (-6.4362, 1.1, 1.6134),  # 5
    (11.3027, 3.5, 1.43389),
    (-21.8132, 0.95, None),
    (10.5877, 4.78, 1.43389),
    (-11.6859, 1.2, 1.59551),
    (-20.4415, 0.3, None),  # 10
    (10.3121, 4.19, 1.43389),
    (-10.0636, 1.1, 1.6779),
    (-30.5735, 0.15, None),
    (3.5706, 4.8205, 1.6779),
    (2.2489, 0.51179, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5444573A/example-5")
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
