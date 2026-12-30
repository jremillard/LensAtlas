"""Camera lens, 10 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.3797, 0.1858, 1.72),  # 1
    (6.0515, 0.006, None),
    (1.0602, 0.0697, 1.72),
    (0.538, 0.2313, None),
    (2.5597, 0.065, 1.757),  # 5
    (0.642, 0.0975, None),
    (3.7555, 0.47, 1.61659),
    (80.9316, 0.0046, None),
    (1.1565, 0.065, 1.67),
    (0.676, 0.3864, 1.5934),  # 10
    (-2.0937, 0.1644, None),
    (-18.7474, 0.176, 1.757),
    (-0.9208, 0.0697, 1.80518),
    (2.0162, 0.1092, None),
    (-3.0293, 0.1301, 1.6968),  # 15
    (-0.9252, 0.0046, None),
    (4.4424, 0.1393, 1.6968),
    (-2.2486, 1.75229, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976365A/embodiment-1")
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
