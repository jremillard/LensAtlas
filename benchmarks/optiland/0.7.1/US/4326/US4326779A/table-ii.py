"""US4326779A/table-ii: microscope objective, 6 elements, 18.267 mm, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.9602

ROWS = [  # radius, thickness, index
    (31.01, 3.0, 1.564),  # 1
    (-93.591, 0.5, None),
    (16.612, 4.0, 1.434),
    (-36.968, 1.5, 1.613),
    (10.41, 4.0, 1.434),  # 5
    (24.89, 17.12, None),
    (15.91, 2.9, 1.434),
    (-18.28, 0.57, None),
    (5.743, 5.0, 1.782),
    (2.835, 1.20194, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4326779A/table-ii")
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
