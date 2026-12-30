"""Camera lens, 9 elements, 100 mm, f/2.06. Optiland 0.7.1.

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
    (63.0681, 7.7252, 1.6968),  # 1
    (1276.2425, 0.1769, None),
    (39.9136, 14.0998, 1.72916),
    (65.1451, 1.1111, None),
    (108.4302, 3.8815, 1.7552),  # 5
    (26.3936, 8.8889, None),
    (INF, 6.6667, None),
    (-41.9502, 2.1258, 1.59551),
    (-304.7574, 1.6111, None),
    (-140.852, 5.3857, 1.7725),  # 10
    (-73.594, 0.1667, None),
    (105.0968, 4.4445, 1.7725),
    (-110.1061, 0.9515, None),
    (-501.3638, 1.9858, 1.51633),
    (53.7064, 2.8756, None),  # 15
    (127.671, 3.3333, 1.6727),
    (85.6474, 2.8667, None),
    (74.4577, 9.447, 1.6516),
    (-129.1349, 43.872184, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792219A/embodiment-2")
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
