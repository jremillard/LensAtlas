"""US4027951A/example-iv: microscope objective, 8 elements, 137.4 mm, NA 0.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.24406

ROWS = [  # radius, thickness, index
    (20.28, 3.2, 1.50032),  # 1
    (-17.0, 0.6, 1.74),
    (-105.0, 0.1, None),
    (13.32, 2.0, 1.62374),
    (51.0, 16.5, None),  # 5
    (-4.6, 0.8, 1.713),
    (9.0, 0.5, None),
    (-9.0, 0.7, 1.713),
    (9.0, 1.5, 1.7552),
    (-21.0, 15.0, None),  # 10
    (-21.0, 2.2, 1.62041),
    (-14.2, 0.1, None),
    (320.0, 3.2, 1.6228),
    (-26.3, 2.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4027951A/example-iv")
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
