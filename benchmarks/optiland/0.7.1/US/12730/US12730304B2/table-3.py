"""US12730304B2/table-3: microscope objective, 15 elements, 8.225 mm, NA 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 16.45

ROWS = [  # radius, thickness, index
    (-44.873, 1.0, 1.581),  # 1
    (14.04, 25.0, 1.613),
    (22.604, 6.243, None),
    (-42.712, 6.106, 1.589),
    (-18.702, 1.669, 1.673),  # 5
    (-42.806, 0.631, None),
    (88.252, 8.081, 1.847),
    (-142.575, 10.312, None),
    (77.638, 25.0, 1.637),
    (45.052, 17.776, 1.439),  # 10
    (-26.083, 10.845, 1.713),
    (-37.642, 4.54, None),
    (60.618, 8.938, 1.439),
    (-46.368, 2.138, 1.637),
    (24.348, 9.896, 1.592),  # 15
    (-205.611, 0.544, None),
    (25.823, 13.153, 1.487),
    (73.714, 0.664, None),
    (13.538, 7.99, 1.456),
    (25.889, 0.1, None),  # 20
    (8.331, 6.725, 1.883),
    (2.084, 1.957, 1.459),
    (INF, 0.302, 1.333),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12730304B2/table-3")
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
