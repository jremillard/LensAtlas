"""Camera lens, 9 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.706, 0.307, 1.713),  # 1
    (5.132, 0.005, None),
    (1.179, 0.148, 1.834),
    (0.641, 0.269, None),
    (6.669, 0.102, 1.834),  # 5
    (0.639, 0.422, None),
    (4.174, 0.268, 1.8061),
    (-1.89, 0.322, None),
    (-1.126, 0.161, 1.48749),
    (-0.77, 1.269, None),  # 10
    (-5.377, 0.309, 1.48749),
    (-0.724, 0.121, 1.84666),
    (-1.642, 0.008, None),
    (171.607, 0.211, 1.48749),
    (-1.82, 0.008, None),  # 15
    (4.19, 0.193, 1.7725),
    (-5.518, 0.684, None),
    (INF, 1.345, 1.5168),
    (INF, -0.000994, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5949589A/table-4")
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
