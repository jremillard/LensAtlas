"""US12493165B2/example-2: microscope objective, 6 elements, 80 mm, NA 0.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.6

ROWS = [  # radius, thickness, index
    (15.4841, 2.087, 1.497),  # 1
    (-83.5544, 0.25, None),
    (15.4462, 3.0, 1.43875),
    (-37.7249, 1.2, 1.755),
    (22.6363, 17.12, None),  # 5
    (-10.1833, 0.9, 1.7725),
    (7.4434, 1.792, 1.43875),
    (77.8135, 10.02, None),
    (25.1944, 3.042, 1.65412),
    (-25.1944, 11.609, None),  # 10
    (INF, 0.00247, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12493165B2/example-2")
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
