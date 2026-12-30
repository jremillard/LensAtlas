"""Zoom lens, 9 elements, 102.43 to 193 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d6, d9, d15
    1: (7.055, 40.819, 4.362, 105.250279),
    2: (27.377, 20.497, 24.684, 105.160979),
    3: (41.972, 5.902, 39.279, 105.030741),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (113.804, 8.12, 1.6935),  # 1
        (-112.521, 2.54, 1.6727),
        (424.128, d3, None),
        (-87.131, 2.01, 1.72),
        (29.983, 5.73, 1.7847),  # 5
        (99.986, d6, None),
        (64.722, 1.46, 1.72151),
        (34.909, 9.0, 1.51112),
        (-74.582, d9, None),
        (68.175, 4.22, 1.72916),  # 10
        (-179.302, 7.03, None),
        (-44.073, 1.74, 1.57309),
        (65.55, 5.98, None),
        (-38.983, 4.94, 1.6935),
        (-29.562, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-13")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
