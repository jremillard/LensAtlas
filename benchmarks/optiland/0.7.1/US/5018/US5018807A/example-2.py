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
    (INF, 11.0, None),  # 1
    (-10.5, 1.05, 1.77861),
    (-10.85, 14.59, None),
    (-17.9, 1.0, 1.61655),
    (-201.87, 1.27, None),  # 5
    (-60.73, 3.31, 1.77861),
    (-30.68, 0.1, None),
    (-456.16, 5.5, 1.77861),
    (-35.92, 106.99, None),
    (INF, 12.68, 1.51462),  # 10
    (-104.67, 18.988, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5018807A/example-2")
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
