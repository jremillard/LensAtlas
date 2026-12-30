"""Camera lens, 6 elements, 36.759 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (325.859, 3.3316, 1.72),  # 1
    (-153.8113, 0.15, None),
    (31.4745, 2.47, 1.62041),
    (15.2028, 20.9973, None),
    (35.6602, 10.7681, 1.8044),  # 5
    (-65.5498, 0.3279, None),
    (INF, 2.4901, None),
    (-24.0271, 1.96, 1.78472),
    (43.5331, 2.05, None),
    (-32.0967, 2.94, 1.62041),  # 10
    (-17.7915, 0.6, None),
    (281.1523, 3.46, 1.61272),
    (-25.2132, 48.28154, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5001510A/embodiment-7")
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
