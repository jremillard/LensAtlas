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
    (-29.65, 3.73, 1.77861),
    (-19.96, 1.63, None),
    (-18.02, 5.0, 1.61655),
    (210.58, 1.4, None),  # 5
    (-174.83, 6.02, 1.77861),
    (-60.44, 8.26, None),
    (9052.2, 4.56, 1.77861),
    (-47.5, 124.12, None),
    (INF, 10.81, 1.51462),  # 10
    (-133.8, 10.042, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5018807A/example-7")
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
