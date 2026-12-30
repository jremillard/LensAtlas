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
    (2.9883, 0.185, 1.6968),  # 1
    (9.3516, 0.0039, None),
    (1.714, 0.0818, 1.618),
    (0.5467, 0.2532, None),
    (1.8936, 0.06, 1.618),  # 5
    (0.6699, 0.14, None),
    (23.0909, 0.3051, 1.7557),
    (-5.3541, 0.005, None),
    (1.076, 0.0633, 1.785),
    (0.6336, 0.1039, None),  # 10
    (0.8961, 0.3138, 1.7003),
    (-2.8234, 0.1143, 1.5725),
    (-2.3429, 0.1552, None),
    (1.9367, 0.0722, 1.92286),
    (1.1427, 0.0569, None),  # 15
    (-7.8761, 0.1185, 1.618),
    (-0.8624, 0.0039, None),
    (-5.8494, 0.05, 1.765),
    (0.8038, 0.2535, 1.60311),
    (-1.1525, 1.75, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3981563A/table-5")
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
