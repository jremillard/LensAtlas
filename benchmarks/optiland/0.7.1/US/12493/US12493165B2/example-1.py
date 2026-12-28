"""US12493165B2/example-1: microscope objective, 6 elements, 71.962 mm, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.5139

ROWS = [  # radius, thickness, index
    (11.9734, 3.033, 1.497),  # 1
    (-100.508, 0.25, None),
    (11.8529, 3.0, 1.43875),
    (-30.8327, 1.2, 1.755),
    (16.9117, 9.869, None),  # 5
    (-9.2794, 0.9, 1.755),
    (6.4679, 2.093, 1.43875),
    (-127.4825, 13.657, None),
    (28.8854, 2.578, 1.65412),
    (-28.8854, 12.539, None),  # 10
    (INF, 0.00753, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12493165B2/example-1")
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
