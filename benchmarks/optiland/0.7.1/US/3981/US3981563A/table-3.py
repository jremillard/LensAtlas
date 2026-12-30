"""Camera lens, 11 elements, 1 mm, f/2.8. Optiland 0.7.1.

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
    (3.016, 0.185, 1.6968),  # 1
    (8.86, 0.0039, None),
    (1.6892, 0.0818, 1.618),
    (0.5519, 0.2532, None),
    (1.7801, 0.06, 1.618),  # 5
    (0.6846, 0.1424, None),
    (-10.5201, 0.2995, 1.7557),
    (-3.2402, 0.005, None),
    (1.0121, 0.0633, 1.785),
    (0.6218, 0.1039, None),  # 10
    (0.8567, 0.3144, 1.7003),
    (-3.0469, 0.1143, 1.5725),
    (-2.2077, 0.1552, None),
    (19.6632, 0.0678, 1.80518),
    (1.2951, 0.0569, None),  # 15
    (38.5074, 0.1261, 1.618),
    (-0.9497, 0.0039, None),
    (-6.896, 0.05, 1.765),
    (0.9558, 0.2027, 1.60311),
    (-1.0057, 1.75, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3981563A/table-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
