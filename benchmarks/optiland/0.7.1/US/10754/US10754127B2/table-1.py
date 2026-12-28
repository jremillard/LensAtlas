"""US10754127B2/table-1: microscope objective, 13 elements, 57 mm, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 34.229

ROWS = [  # radius, thickness, index
    (174.5, 13.25, 1.671024),  # 1
    (-3200.0, 1.0, None),
    (69.98, 15.6, 1.739999),
    (150.714, 31.92, None),
    (222.59, 4.0, 1.746931),  # 5
    (26.42, 30.5, None),
    (-336.84, 25.0, 1.612934),
    (38.68, 8.12, None),
    (50.35, 19.8, 1.671024),
    (-44.253, 0.5, None),  # 10
    (INF, 0.5, None),
    (89.77, 7.3, 1.656913),
    (-30.2, 2.5, 1.805181),
    (32.214, 1.57, None),
    (36.85, 10.4, 1.656913),  # 15
    (-24.21, 25.0, 1.805181),
    (89.0, 1.0, None),
    (122.0, 29.9, 1.846663),
    (-55.534, 0.3, None),
    (52.986, 3.1, 1.746931),  # 20
    (26.89, 10.5, 1.846663),
    (114.485, 0.5, None),
    (21.8, 6.3, 1.846663),
    (17.039, 19.462, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US10754127B2/table-1")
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
