"""US12493165B2/example-3: microscope objective, 6 elements, 36 mm, NA 0.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.8

ROWS = [  # radius, thickness, index
    (9.962, 3.16, 1.51823),  # 1
    (-102.0044, 0.535, None),
    (7.6813, 3.133, 1.43875),
    (-24.6954, 1.5, 1.804),
    (5.5361, 7.807, None),  # 5
    (-7.2915, 4.66, 1.6134),
    (15.6126, 5.707, 1.43875),
    (-10.4061, 0.2, None),
    (36.1028, 1.847, 1.72916),
    (-25.0411, 20.289, None),  # 10
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12493165B2/example-3")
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
out["fg1"] = value(build(ROWS[8:10]).paraxial.f2())
out["fg2"] = value(build(ROWS[2:8]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:2]).paraxial.f2())
print(json.dumps(out))
