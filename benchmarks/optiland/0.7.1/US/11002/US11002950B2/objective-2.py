"""US11002950B2/objective-2: microscope objective, 15 elements, 45 mm, NA 0.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 31.5

ROWS = [  # radius, thickness, index
    (84.8721, 7.965, 1.755),  # 1
    (66.2821, 2.9851, 1.65412),
    (344.2673, 0.1, None),
    (37.523, 7.9831, 1.43875),
    (-473.887, 0.1, None),  # 5
    (29.2068, 11.0349, 1.43875),
    (-112.9107, 10.1457, 1.6516),
    (11.8433, 2.9996, None),
    (-21.6635, 1.3618, 1.61336),
    (16.9256, 7.2911, 1.43875),  # 10
    (-23.9625, 0.1, None),
    (82.8972, 4.8199, 1.43875),
    (-46.8362, 0.1, None),
    (-118.9664, 8.4043, 1.6968),
    (33.6197, 14.5453, 1.497),  # 15
    (-14.4057, 5.1924, 1.52249),
    (-21.6715, 0.1, None),
    (259.4907, 2.4849, 1.6968),
    (57.0645, 3.0, 1.43875),
    (-93.3157, 0.1, None),  # 20
    (21.6693, 10.0857, 1.6516),
    (32.8824, 13.0344, 1.755),
    (21.3341, 5.0, None),
    (INF, 0.17, 1.521),
    (INF, 0.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11002950B2/objective-2")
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
out["fg1"] = value(build(ROWS[11:23]).paraxial.f2())
out["fg2"] = value(build(ROWS[5:11]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
