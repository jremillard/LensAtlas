"""US6226119B1/table-1: stereo microscope objective, 12 elements, 36 mm, NA 0.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20.16

ROWS = [  # radius, thickness, index
    (87.04, 6.8, 1.48479),  # 1
    (-248.625, 4.3, None),
    (-51.848, 5.5, 1.6445),
    (33.156, 21.3, 1.65016),
    (-59.222, 2.1, None),  # 5
    (110.616, 11.3, 1.497),
    (-55.905, 5.5, 1.6445),
    (55.905, 1.1, None),
    (65.473, 9.8, 1.6228),
    (-137.71, 2.0, None),  # 10
    (85.233, 9.9, 1.72342),
    (-32.302, 4.0, 1.755),
    (6321.393, 2.7, None),
    (-64.339, 3.4, 1.7185),
    (43.481, 22.3, 1.497),  # 15
    (-39.243, 0.13, None),
    (15.96, 8.627, 1.497),
    (-35.527, 2.198, 1.79952),
    (-133.821, 1.5, None),
    (INF, 4.0, 1.52287),  # 20
    (INF, 6.51666, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6226119B1/table-1")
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
