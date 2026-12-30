"""Camera lens, 8 elements, 100.1 mm. Optiland 0.7.1.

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
    (92.362, 7.59, 1.618),  # 1
    (358.61, 0.93, None),
    (50.24, 10.37, 1.618),
    (144.75, 0.28, None),
    (47.014, 3.24, 1.805),  # 5
    (29.706, 11.19, 1.667),
    (55.105, 11.18, None),
    (175.09, 2.03, 1.805),
    (26.165, 50.07, None),
    (19.786, 7.78, 1.786),  # 10
    (-136.36, 3.81, 1.648),
    (26.236, 6.95, None),
    (INF, 5.05, 1.487),
    (INF, 0.04141579, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6839186B2/embodiment-4")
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
