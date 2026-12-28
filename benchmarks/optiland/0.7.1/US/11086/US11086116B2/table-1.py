"""US11086116B2/table-1: microscope objective, 15 elements, 4.4999 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 12.5997

ROWS = [  # radius, thickness, index
    (9.2174, 1.8859, 1.8629),  # 1
    (13.3247, 0.1517, None),
    (8.4408, 1.6421, 1.68082),
    (11.6567, 0.5799, None),
    (11.7911, 2.3279, 1.88815),  # 5
    (4.3629, 4.9408, None),
    (-4.6287, 1.1537, 1.64132),
    (20.2873, 5.279, 1.57098),
    (-7.3026, 0.1, None),
    (55.4175, 4.1, 1.43986),  # 10
    (-8.7006, 0.55, 1.64132),
    (19.1693, 3.9396, 1.43986),
    (-18.3595, 0.2, None),
    (15.1549, 5.0748, 1.57098),
    (-30.2053, 0.55, 1.67717),  # 15
    (11.4164, 6.488, 1.43986),
    (-21.9126, 0.125, None),
    (12.5464, 3.7417, 1.57098),
    (INF, 0.125, None),
    (4.8951, 3.0053, 1.88815),  # 20
    (5.6526, 0.125, None),
    (3.8939, 2.5917, 1.88815),
    (1.02, 0.6, 1.51825),
    (INF, 0.1349, 1.51793),
    (INF, 0.17, 1.52626),  # 25
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11086116B2/table-1")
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
