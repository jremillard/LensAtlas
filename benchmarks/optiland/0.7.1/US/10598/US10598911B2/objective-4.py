"""US10598911B2/objective-4: microscope objective, 15 elements, 4.504 mm, NA 1.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12.431

ROWS = [  # radius, thickness, index
    (9.52, 1.691, 1.84666),  # 1
    (13.348, 0.15, None),
    (8.595, 1.42, 1.72916),
    (11.142, 0.748, None),
    (11.442, 3.119, 1.883),  # 5
    (4.2567, 4.233, None),
    (-4.4581, 1.0, 1.63775),
    (18.2659, 5.372, 1.56907),
    (-7.1635, 0.15, None),
    (50.5554, 4.314, 1.43875),  # 10
    (-8.5254, 0.7, 1.63775),
    (21.3625, 3.762, 1.43875),
    (-18.4334, 0.2, None),
    (15.7804, 5.284, 1.56907),
    (-21.5942, 0.8, 1.673),  # 15
    (12.0683, 5.875, 1.43875),
    (-20.6252, 0.15, None),
    (12.1444, 3.75, 1.56907),
    (2928.3365, 0.15, None),
    (4.9331, 2.935, 1.883),  # 20
    (5.7317, 0.15, None),
    (3.9162, 2.631, 1.883),
    (1.02, 0.6, 1.51633),
    (INF, 0.157, 1.51495),
    (INF, 0.17, 1.52397),  # 25
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10598911B2/objective-4")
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
