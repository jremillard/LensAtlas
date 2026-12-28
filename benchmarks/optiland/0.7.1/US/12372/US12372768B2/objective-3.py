"""US12372768B2/objective-3: microscope objective, 11 elements, 8.997 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 11.6961

ROWS = [  # radius, thickness, index
    (9.4276, 3.2353, 1.81643),  # 1
    (40.2859, 1.1255, 1.7434),
    (6.3324, 5.506, None),
    (-6.284, 1.541, 1.67717),
    (36.3792, 5.4442, 1.6052),  # 5
    (-9.3665, 0.2, None),
    (53.6246, 4.9398, 1.43986),
    (-10.6634, 1.0, 1.62409),
    (500.0, 0.2007, None),
    (20.1597, 3.3187, 1.57098),  # 10
    (-87.9055, 0.2295, None),
    (31.8199, 1.0, 1.64132),
    (11.0138, 5.457, 1.43986),
    (-61.0527, 1.3465, None),
    (16.7783, 2.7935, 1.82017),  # 15
    (59.6793, 0.2237, None),
    (12.167, 8.4722, 1.8976),
    (10.2076, 3.4661, None),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12372768B2/objective-3")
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
