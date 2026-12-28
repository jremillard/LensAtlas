"""US12535649B2/objective-4: microscope objective, 14 elements, 3.6 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.76

ROWS = [  # radius, thickness, index
    (73.8152, 0.796, 1.80518),  # 1
    (-33.3089, 4.548, None),
    (39.7297, 0.941, 1.76182),
    (-10.8194, 1.0, 1.48749),
    (4.1357, 2.29, None),  # 5
    (-3.0222, 2.57, 1.65412),
    (-31.8644, 4.711, 1.56907),
    (-6.1484, 0.2, None),
    (241.4394, 4.506, 1.43875),
    (-6.0053, 1.0, 1.6134),  # 10
    (11.4067, 4.017, 1.43875),
    (-16.9791, 0.25, None),
    (12.395, 5.647, 1.43875),
    (-14.6608, 2.651, 1.673),
    (-49.6209, 2.208, None),  # 15
    (19.4171, 1.659, 1.6134),
    (8.0669, 5.361, 1.43875),
    (-37.1063, 0.15, None),
    (9.4401, 2.031, 1.56907),
    (30.7266, 0.2, None),  # 20
    (5.5048, 2.359, 1.883),
    (8.3496, 3.906, None),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12535649B2/objective-4")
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
out["fg1"] = value(build(ROWS[12:22]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:12]).paraxial.f2())
print(json.dumps(out))
