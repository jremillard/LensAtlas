"""Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 243.305  # of the object

ROWS = [  # radius, thickness, index
    (4158.94, 39.139, 1.52975),  # 1
    (-349.647, 10.987, None),
    (238.434, 27.97, 1.52975),
    (509.663, 104.553, None),
    (93.638, 32.459, 1.49898),  # 5
    (261.559, 1.096, None),
    (78.497, 25.158, 1.50726),
    (272.203, 3.364, None),
    (332.21, 6.881, 1.59064),
    (47.904, 11.24, None),  # 10
    (58.581, 14.036, 1.49898),
    (54.334, 20.625, None),
    (INF, 20.625, None),
    (-54.334, 14.036, 1.49898),
    (-58.581, 11.24, None),  # 15
    (-47.904, 6.881, 1.59064),
    (-332.21, 3.364, None),
    (-272.203, 25.158, 1.50726),
    (-78.497, 1.096, None),
    (-261.559, 32.459, 1.49898),  # 20
    (-93.638, 104.553, None),
    (-509.663, 27.97, 1.52975),
    (-238.434, 10.987, None),
    (349.647, 39.139, 1.52975),
    (-4158.94, 243.305, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813088B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
