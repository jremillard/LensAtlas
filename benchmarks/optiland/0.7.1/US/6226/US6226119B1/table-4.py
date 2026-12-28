"""US6226119B1/table-4: stereo microscope objective, 12 elements, 30 mm, NA 0.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 19.8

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
    (-137.71, 2.8, None),  # 10
    (63.333, 9.99, 1.72342),
    (-30.787, 5.29, 1.7725),
    (-271.504, 2.7, None),
    (-56.501, 5.1, 1.7185),
    (19.424, 19.4, 1.497),  # 15
    (-30.245, 0.4, None),
    (13.455, 6.8, 1.6228),
    (1357.079, 6.2, 1.51633),
    (67.993, 0.7, None),
    (INF, 1.5, 1.52287),  # 20
    (INF, 2.54991, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6226119B1/table-4")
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
