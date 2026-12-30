"""Camera lens, 13 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (234.4, 6.5, 1.6031),  # 1
    (115.9, 48.9, None),
    (281.5, 14.1, 1.734),
    (121.9, 56.5, None),
    (600.7, 27.6, 1.62),  # 5
    (-416.3, 7.1, None),
    (205.1, 9.3, 1.7995),
    (129.4, 14.5, None),
    (280.4, 8.1, 1.5523),
    (111.9, 42.1, 1.72),  # 10
    (-101.4, 12.6, 1.5613),
    (-13184.4, 0.5, None),
    (102.0, 6.4, 1.72),
    (47.5, 16.9, None),
    (INF, 4.3, 1.5168),  # 15
    (INF, 0.0, None),
    (485.3, 11.7, 1.8051),
    (-264.1, 9.9, None),
    (-5686.1, 62.1, 1.4645),
    (-66.7, 0.5, None),  # 20
    (-273.7, 6.5, 1.8051),
    (151.0, 14.6, None),
    (-725.0, 23.4, 1.4645),
    (-100.0, 0.5, None),
    (-3616.9, 18.7, 1.6204),  # 25
    (-200.9, 200.0818, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3966306A/table-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
