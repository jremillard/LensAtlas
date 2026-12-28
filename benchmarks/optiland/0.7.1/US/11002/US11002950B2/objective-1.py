"""US11002950B2/objective-1: microscope objective, 12 elements, 45 mm, NA 0.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 25.2

ROWS = [  # radius, thickness, index
    (33.3084, 4.7504, 1.497),  # 1
    (-813.6555, 0.1, None),
    (36.1714, 5.6212, 1.497),
    (-121.6762, 3.7458, 1.48749),
    (69.1104, 0.1, None),  # 5
    (22.236, 7.5166, 1.43875),
    (-67.166, 8.1854, 1.6968),
    (9.0597, 5.6013, None),
    (-17.1025, 1.4027, 1.61336),
    (34.7339, 6.2309, 1.43875),  # 10
    (-18.1966, 0.1, None),
    (31.0716, 3.0956, 1.755),
    (16.3222, 9.3094, 1.497),
    (-9.7269, 5.9111, 1.48749),
    (-17.5309, 0.1, None),  # 15
    (20.8816, 7.6698, 1.6779),
    (15.769, 7.1907, 1.755),
    (20.3849, 5.0, None),
    (INF, 0.17, 1.521),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11002950B2/objective-1")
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
out["fg1"] = value(build(ROWS[11:18]).paraxial.f2())
out["fg2"] = value(build(ROWS[5:11]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
