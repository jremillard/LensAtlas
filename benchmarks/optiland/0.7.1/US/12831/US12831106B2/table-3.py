"""US12831106B2/table-3: microscope objective, 7 elements, 100 mm, NA 0.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius, thickness, index
    (16.263, 4.953, 1.49782),  # 1
    (-158.897, 1.0, None),
    (18.469, 3.877, 1.43254),
    (-39.045, 1.503, 1.834),
    (195.29, 1.0, None),  # 5
    (-345.459, 1.701, 1.80809),
    (-31.725, 1.0, 1.83481),
    (21.999, 16.889, None),
    (-8.247, 1.0, 1.59319),
    (-28.258, 19.889, None),  # 10
    (55.854, 2.237, 1.673),
    (-37.069, 8.98, None),
    (INF, 0.17, 1.52216),
    (INF, 0.84611, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12831106B2/table-3")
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
