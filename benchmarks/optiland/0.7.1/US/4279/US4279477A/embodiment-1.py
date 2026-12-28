"""US4279477A/embodiment-1: microscope objective, 6 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (4.5056, 0.1894, 1.43389),  # 1
    (-0.8443, 0.1086, 1.61659),
    (-2.3172, 0.0316, None),
    (1.0139, 0.1768, 1.48749),
    (3.6847, 1.2629, None),  # 5
    (0.4488, 0.1894, 1.43389),
    (-0.5891, 0.0436, 1.57957),
    (-4.3251, 0.0051, None),
    (0.3664, 0.2399, 1.61659),
    (0.2293, 0.00505, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4279477A/embodiment-1")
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
out["fg1"] = value(build(ROWS[5:10]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
