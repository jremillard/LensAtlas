"""US4591243A/embodiment-3: microscope objective, 11 elements, 1 mm, NA 0.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1

ROWS = [  # radius, thickness, index
    (-1.2426, 0.774, 1.726),  # 1
    (1.6017, 0.774, 1.78472),
    (-1.8581, 0.026, None),
    (222.3991, 0.276, 1.497),
    (-1.5201, 0.209, 1.71736),  # 5
    (3.3423, 1.189, None),
    (-9.972, 0.518, 1.74),
    (4.2614, 1.246, 1.497),
    (-3.6048, 0.339, None),
    (6.9004, 1.022, 1.6779),  # 10
    (-2.3314, 0.453, 1.6445),
    (2.824, 1.422, 1.43389),
    (-7.9819, 0.197, None),
    (4.0044, 0.727, 1.497),
    (-8.8889, 0.05, None),  # 15
    (2.2332, 0.662, 1.7725),
    (3.4901, 2.232, None),
    (INF, 0.261, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4591243A/embodiment-3")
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
