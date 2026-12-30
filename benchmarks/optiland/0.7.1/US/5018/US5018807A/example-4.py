"""f-theta scanning lens, 100 mm, F/20, five lenses for 632.8 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 10.0, None),  # 1
    (-36.4, 1.55, 1.77861),
    (-17.7, 1.82, None),
    (-14.32, 5.0, 1.61655),
    (160.77, 2.16, None),  # 5
    (-586.93, 5.11, 1.77861),
    (-382.79, 2.87, None),
    (-385.16, 9.44, 1.77861),
    (-31.13, 121.82, None),
    (INF, 13.4, 1.51462),  # 10
    (-98.98, 10.836, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5018807A/example-4")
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
out["f_lens2"] = None  # this program cannot calculate it
out["f_lens5"] = None  # this program cannot calculate it
print(json.dumps(out))
