"""US4588264A/embodiment-3: microscope objective, 13 elements, 1 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.8

ROWS = [  # radius, thickness, index
    (3.0819, 0.6848, 1.614),  # 1
    (-2.0436, 0.4158, 1.69758),
    (2.0436, 0.5136, None),
    (-1.8403, 1.2717, 1.71356),
    (10.7367, 4.4021, 1.49805),  # 5
    (-3.4756, 0.8755, None),
    (20.4677, 0.3913, 1.48743),
    (4.158, 2.9347, 1.43388),
    (-4.2152, 0.9782, 1.75031),
    (-15.1363, 0.0245, None),  # 10
    (8.608, 2.8858, 1.43388),
    (-4.5979, 1.7951, 1.7571),
    (-10.6872, 0.0245, None),
    (7.1415, 2.1032, 1.6142),
    (-185.0551, 0.0489, None),  # 15
    (3.0604, 2.2108, 1.49805),
    (-21.5169, 0.9196, 1.75471),
    (3.5948, 0.0245, None),
    (1.619, 0.9782, 1.74868),
    (3.082, 0.74011, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4588264A/embodiment-3")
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
