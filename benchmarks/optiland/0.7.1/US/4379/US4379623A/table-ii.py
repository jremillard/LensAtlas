"""US4379623A/table-ii: microscope objective, 10 elements, 4.563 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.3008

ROWS = [  # radius, thickness, index
    (37.5, 1.3, 1.523),  # 1
    (7.599, 2.0, 1.785),
    (8.388, 3.9, None),
    (10.9, 1.3, 1.699),
    (6.707, 4.0, 1.487),  # 5
    (-5.603, 1.3, 1.517),
    (-56.403, 5.9, None),
    (9.015, 3.4, 1.487),
    (-6.538, 1.3, 1.517),
    (INF, 0.57, None),  # 10
    (4.8, 3.3, 1.487),
    (-12.936, 1.2, 1.523),
    (12.57, 0.182, None),
    (2.518, 2.3, 1.786),
    (2.157, 0.41048, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4379623A/table-ii")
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
