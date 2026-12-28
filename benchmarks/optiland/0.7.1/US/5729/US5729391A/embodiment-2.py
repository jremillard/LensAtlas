"""US5729391A/embodiment-2: microscope objective, 10 elements, 10 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15

ROWS = [  # radius, thickness, index
    (-13.3198, 2.1, 1.52682),  # 1
    (30.036, 5.15, 1.72342),
    (-25.703, 16.1, None),
    (-79.429, 1.4, 1.52682),
    (31.88, 7.0, 1.43388),  # 5
    (-15.2012, 1.7, 1.67162),
    (-26.409, 0.15, None),
    (19.6043, 7.0, 1.43388),
    (-21.8002, 1.2, 1.67162),
    (60.92, 0.15, None),  # 10
    (25.666, 3.5, 1.49782),
    (-129.288, 0.3, None),
    (13.13, 5.4, 1.49782),
    (36.911, 0.15, None),
    (8.7301, 8.95, 1.6935),  # 15
    (4.7705, 1.24, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5729391A/embodiment-2")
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
