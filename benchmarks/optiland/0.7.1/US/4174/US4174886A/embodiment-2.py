"""Camera lens, 8 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (149.52, 4.13, 1.5688),  # 1
    (48.443, 34.94, None),
    (110.406, 26.08, 1.7725),
    (-67.66, 4.37, 1.6172),
    (-263.527, 0.33, None),  # 5
    (84.689, 8.05, 1.757),
    (105.198, 14.78, None),
    (-134.436, 9.45, 1.6997),
    (97.667, 6.4, None),
    (-234.924, 3.0, 1.8052),  # 10
    (92.306, 15.0, 1.757),
    (-75.752, 0.33, None),
    (4870.89, 8.08, 1.7856),
    (-140.806, 105.640319, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4174886A/embodiment-2")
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
