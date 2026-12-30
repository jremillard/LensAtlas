"""Camera lens, 6 elements, 100 mm, f/3.6. Optiland 0.7.1.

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
    (37.6419, 9.1366, 1.7725),  # 1
    (79.6905, 4.8055, None),
    (-138.0254, 2.5426, 1.78472),
    (62.9575, 7.2829, None),
    (71.0279, 9.9741, 1.8061),  # 5
    (-123.21, 4.621, None),
    (INF, 19.747, None),
    (-22.7189, 2.5426, 1.50137),
    (-34.2129, 1.8935, None),
    (-8522.683, 8.8648, 1.757),  # 10
    (-58.1729, 7.327, None),
    (-71.4369, 10.1704, 1.69895),
    (643.505, 30.954015, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653870A/embodiment-2-with-auxiliary-lens-group")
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
