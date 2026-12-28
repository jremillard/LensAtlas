"""US12372768B2/objective-1: microscope objective, 11 elements, 8.9968 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 10.7962

ROWS = [  # radius, thickness, index
    (10.2299, 3.5697, 1.81643),  # 1
    (282.4159, 1.2, 1.7434),
    (6.5289, 4.7868, None),
    (-6.3158, 1.5, 1.67717),
    (33.7076, 4.971, 1.62033),  # 5
    (-9.5094, 0.2664, None),
    (34.4567, 4.9999, 1.43986),
    (-11.0585, 1.2, 1.62409),
    (93.0246, 0.3, None),
    (22.4173, 3.2787, 1.57098),  # 10
    (-43.0506, 0.7449, None),
    (54.4275, 1.2, 1.61664),
    (11.2089, 4.8718, 1.43986),
    (-90.9109, 0.9526, None),
    (17.5195, 2.5576, 1.75844),  # 15
    (534.4304, 0.3, None),
    (12.4513, 9.0, 1.88815),
    (10.6173, 3.6004, None),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12372768B2/objective-1")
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
