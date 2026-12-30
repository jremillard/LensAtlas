"""Projection lens, 14 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.7128, 0.5601, 1.7923),  # 1
    (9.5327, 0.2037, None),
    (2.4934, 0.163, 1.7259),
    (1.5179, 0.3291, None),
    (2.9417, 0.1222, 1.7725),  # 5
    (1.4286, 0.5599, None),
    (-3.3143, 0.1018, 1.8467),
    (3.3868, 0.974, None),
    (-13.2042, 0.3361, 1.5163),
    (-2.1896, 2.0555, None),  # 10
    (3.4063, 0.0937, 1.5635),
    (2.3421, 0.1886, 1.8052),
    (-198.5832, 0.9672, None),
    (3.9366, 0.3613, 1.7283),
    (-0.926, 0.0937, 1.6889),  # 15
    (1.7647, 0.1023, None),
    (-182.0326, 0.4086, 1.4875),
    (-0.8297, 0.0937, 1.8467),
    (-2.1482, 0.6652, None),
    (-5.3824, 0.299, 1.713),  # 20
    (-1.8421, 0.0122, None),
    (4.5873, 0.5039, 1.7489),
    (-1.7965, 0.1018, 1.8467),
    (-8.1451, 0.7044, None),
    (INF, 1.7436, 1.5163),  # 25
    (INF, -0.000614, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317269B1/example-1")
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
