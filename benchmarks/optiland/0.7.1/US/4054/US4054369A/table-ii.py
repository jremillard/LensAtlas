"""US4054369A/table-ii: microscope objective, 5 elements, 18.275 mm, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.1375

ROWS = [  # radius, thickness, index
    (22.522, 3.5, 1.56874),  # 1
    (-14.694, 1.5, 1.78444),
    (-520.45, 12.171, None),
    (27.46, 2.5, 1.65833),
    (-43.468, 2.696, None),  # 5
    (8.54, 2.5, 1.65833),
    (59.053, 1.622, None),
    (-71.456, 1.5, 1.54062),
    (5.2, 4.8088, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4054369A/table-ii")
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
