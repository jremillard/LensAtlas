"""US7646542B2/embodiment-1: microscope objective, 14 elements, 18 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 28.8

ROWS = [  # radius, thickness, index
    (30.4292, 5.5916, 1.673),  # 1
    (INF, 3.3, 1.51633),
    (52.7292, 0.5298, None),
    (14.2704, 6.8611, 1.43875),
    (28.6362, 2.4, 1.788),  # 5
    (10.6688, 8.7105, None),
    (-15.8401, 2.1, 1.6134),
    (35.4936, 6.337, 1.43875),
    (-17.755, 0.4918, None),
    (21.5268, 8.8294, 1.43875),  # 10
    (-15.6187, 2.3, 1.7725),
    (INF, 0.4775, None),
    (32.0412, 2.9889, 1.43875),
    (INF, 1.9779, None),
    (-192.794, 2.4, 1.7725),  # 15
    (28.7977, 7.8237, 1.43875),
    (-21.7103, 0.1139, None),
    (21.451, 4.4184, 1.497),
    (INF, 0.4246, None),
    (11.3001, 6.1369, 1.603),  # 20
    (8.8338, 0.7875, None),
    (8.0452, 7.7502, 1.7865),
    (7.3878, 1.36681, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7646542B2/embodiment-1")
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
print(json.dumps(out))
