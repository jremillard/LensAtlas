"""US12372768B2/objective-2: microscope objective, 11 elements, 8.997 mm, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 9.8967

ROWS = [  # radius, thickness, index
    (9.5936, 3.3809, 1.81643),  # 1
    (INF, 1.2064, 1.7434),
    (6.2403, 4.2895, None),
    (-6.2637, 1.5, 1.67717),
    (21.2324, 4.925, 1.62033),  # 5
    (-9.2998, 0.317, None),
    (40.0417, 3.8454, 1.43986),
    (-11.0436, 1.502, 1.62409),
    (54.2778, 0.4311, None),
    (19.8121, 2.6729, 1.49846),  # 10
    (-57.8054, 1.603, None),
    (54.1718, 1.5715, 1.61669),
    (11.6881, 5.0365, 1.43986),
    (-33.9655, 0.7708, None),
    (16.0029, 2.5, 1.75844),  # 15
    (88.3803, 0.371, None),
    (13.0336, 9.9104, 1.88815),
    (11.5092, 3.4666, None),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12372768B2/objective-2")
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
out["fg1"] = value(build(ROWS[14:18]).paraxial.f2())
out["fg2"] = value(build(ROWS[11:14]).paraxial.f2())
out["fg3"] = value(build(ROWS[9:11]).paraxial.f2())
out["fg4"] = value(build(ROWS[6:9]).paraxial.f2())
out["fg5"] = value(build(ROWS[3:6]).paraxial.f2())
out["fg6"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
