"""US3925910A/example-1: microscope objective, 8 elements, 11.51 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.208

ROWS = [  # radius, thickness, index
    (11.782, 1.7, 1.6968),  # 1
    (88.716, 0.16, None),
    (6.629, 4.2, 1.48656),
    (63.654, 1.62, 1.64769),
    (3.127, 3.02, None),  # 5
    (-3.982, 3.03, 1.62588),
    (11.03, 3.44, 1.618),
    (-6.923, 0.28, None),
    (14.127, 2.14, 1.48656),
    (-7.304, 1.09, 1.6398),  # 10
    (-15.0, 0.11, None),
    (6.007, 1.93, 1.788),
    (16.437, 5.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3925910A/example-1")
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
