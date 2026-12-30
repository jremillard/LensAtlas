"""Telephoto lens, 11 elements, 100 mm. Optiland 0.7.1.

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
    (57.7405, 8.6598, 1.4565),  # 1
    (-259.0883, 0.2021, None),
    (46.3425, 6.8041, 1.618),
    (218.5592, 3.0103, None),
    (-2292.0957, 2.8866, 1.65412),  # 5
    (33.3375, 2.8866, None),
    (41.5626, 5.6082, 1.497),
    (345.6092, 14.205, None),
    (-80.4007, 3.5052, 1.734),
    (-48.8973, 2.0619, 1.4645),  # 10
    (73.0621, 4.076, None),
    (387.0852, 3.299, 1.68893),
    (-41.6552, 1.6495, 1.51742),
    (29.362, 18.3, None),
    (59.3546, 3.0928, 1.734),  # 15
    (-43.3501, 1.2371, None),
    (-41.1688, 1.2371, 1.61293),
    (29.1501, 2.7629, 1.6779),
    (-250.4883, 1.6495, None),
    (INF, 1.0309, 1.51633),  # 20
    (INF, 30.99618, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4534626A/embodiment-3")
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
out["f_b"] = None  # this program cannot calculate it
out["f_c"] = None  # this program cannot calculate it
print(json.dumps(out))
