"""US4588264A/embodiment-1: microscope objective, 11 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (3.3732, 0.4297, 1.74127),  # 1
    (-3.3732, 0.7161, 1.74868),
    (1.2321, 2.7785, None),
    (-3.7356, 0.3724, 1.71763),
    (19.194, 1.7616, 1.49805),  # 5
    (-2.3409, 0.0086, None),
    (18.1066, 0.2864, 1.61705),
    (3.4367, 1.7187, 1.43388),
    (-2.9229, 0.2864, 1.75031),
    (-6.5873, 0.0286, None),  # 10
    (4.8696, 1.8619, 1.43388),
    (-3.3514, 0.5442, 1.75716),
    (-6.0714, 0.0086, None),
    (3.7418, 0.7877, 1.49805),
    (32.1403, 0.0086, None),  # 15
    (1.8908, 0.802, 1.62254),
    (3.2947, 1.7736, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4588264A/embodiment-1")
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
