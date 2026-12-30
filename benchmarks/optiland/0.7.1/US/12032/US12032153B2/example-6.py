"""Endoscope objective, 6 elements, 1 mm, f/3.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3946, 1.88815),  # 1
    (1.0615, 1.1566, None),
    (4.7357, 0.8344, 1.85504),
    (INF, 0.0395, None),
    (INF, 0.4736, 1.49557),  # 5
    (INF, 0.0395, None),
    (INF, 0.7893, 1.88815),
    (-2.5233, 0.0474, None),
    (INF, 0.0474, None),
    (INF, 0.5525, None),  # 10
    (3.9748, 1.0261, 1.88815),
    (-1.7531, 0.4736, 1.97189),
    (INF, 0.0789, None),
    (INF, 0.7104, 1.75844),
    (-6.086, 0.3092, None),  # 15
    (INF, 0.7893, 1.51825),
    (INF, 0.0158, 1.515),
    (INF, 0.5525, 1.507),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12032153B2/example-6")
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
