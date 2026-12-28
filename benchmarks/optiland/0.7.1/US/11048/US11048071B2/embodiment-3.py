"""US11048071B2/embodiment-3: microscope objective, 10 elements, 9 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (10.7423, 3.2462, 1.738),  # 1
    (19.5016, 0.1886, None),
    (11.5747, 2.4854, 1.58913),
    (6.1396, 5.0, None),
    (-7.7482, 1.5, 1.63775),  # 5
    (22.0444, 5.3638, 1.43875),
    (-9.85, 0.2448, None),
    (13.3781, 5.1722, 1.43875),
    (-20.0426, 1.5, 1.63775),
    (10.6104, 4.9835, 1.43875),  # 10
    (-38.8862, 4.6645, None),
    (28.081, 3.8574, 1.43875),
    (-23.7065, 0.3283, None),
    (7.7412, 4.0708, 1.43875),
    (21.3731, 0.3439, None),  # 15
    (4.9459, 5.1142, 1.603),
    (3.1485, 1.17, None),
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11048071B2/embodiment-3")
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
out["fg1"] = value(build(ROWS[4:17]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:4]).paraxial.f2())
print(json.dumps(out))
