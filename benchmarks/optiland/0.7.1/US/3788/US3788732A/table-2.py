"""US3788732A/table-2: microscope eyepiece, 6 elements, 39.65 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.9824

ROWS = [  # radius, thickness, index
    (INF, 18.6, None),  # 1: stop
    (-86.4, 4.0, 1.6014),
    (25.03, 10.107, 1.7335),
    (-25.03, 0.2, None),
    (25.03, 10.107, 1.7335),  # 5
    (-25.03, 4.0, 1.6014),
    (86.4, 3.074, None),
    (-17.0, 1.5, 1.74077),
    (28.715, 15.342, None),
    (-330.03, 8.0, 1.6968),  # 10
    (-26.47, -15.918, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3788732A/table-2")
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
