"""Wide-angle lens, 8 elements, 4.48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.013, 0.622, 1.497),  # 1
    (6.05, 0.1, None),
    (7.973, 0.22, 1.68),
    (4.819, 0.1, None),
    (5.289, 0.319, 1.535),  # 5
    (23.454, 0.362, None),
    (-187.0, 0.301, 1.65),
    (-186.188, 0.207, None),
    (-7.1, 0.261, 1.535),
    (-7.169, 0.156, None),  # 10
    (3.466, 0.275, 1.614),
    (2.532, 0.173, None),
    (6.436, 0.43, 1.544),
    (-3.522, 0.734, None),
    (22.01, 0.36, 1.535),  # 15
    (1.549, 0.2, None),
    (INF, 0.11, 1.517),
    (INF, 0.57, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12736776B2/example-6")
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
