"""US9235038B1/table-3: microscope tube lens with telescope, 7 elements, 359.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 17.992

ROWS = [  # radius, thickness, index
    (INF, 153.85, None),  # 1
    (34.95, 6.9, 1.434),
    (-217.78, 4.09, 1.654),
    (217.78, 48.97, None),
    (-23.36, 2.96, 1.589),  # 5
    (254.45, 5.7, 1.805),
    (-131.01, 10.04, None),
    (188.19, 14.7, 1.434),
    (-188.19, 8.24, None),
    (148.45, 16.0, 1.434),  # 10
    (-148.45, 6.6, 1.638),
    (903.6, 153.63, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US9235038B1/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
