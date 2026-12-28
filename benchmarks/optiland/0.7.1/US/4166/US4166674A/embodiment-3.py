"""US4166674A/embodiment-3: microscope objective, 6 elements, 1 mm, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.26

ROWS = [  # radius, thickness, index
    (0.7606, 0.1253, 1.62041),  # 1
    (-3.2004, 0.0213, None),
    (0.3476, 0.1122, 1.497),
    (-0.7763, 0.2922, 1.5927),
    (0.142, 0.1362, None),  # 5
    (-0.1658, 0.0275, 1.72),
    (0.3508, 0.0991, 1.7725),
    (-0.2267, 0.0249, None),
    (0.6104, 0.0894, 1.8061),
    (-3.3947, 0.419, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4166674A/embodiment-3")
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
