"""Camera lens, 9 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (408.859, 35.151, 1.618),  # 1
    (1326.694, 0.485, None),
    (142.718, 5.828, 1.618),
    (78.421, 32.426, None),
    (128.29, 5.865, 1.618),  # 5
    (81.441, 18.98, None),
    (161.794, 5.842, 1.618),
    (78.193, 22.788, None),
    (INF, 7.282, 1.51633),
    (INF, 0.485, None),  # 10
    (325.243, 88.18, 1.80518),
    (-381.074, 13.592, None),
    (807.84, 60.41, 1.72916),
    (-156.014, 0.388, None),
    (-497.315, 7.661, 1.92286),  # 15
    (194.265, 15.638, None),
    (-4152.361, 34.213, 1.72916),
    (-187.957, 0.485, None),
    (336.916, 22.55, 1.72916),
    (-403.796, 179.427, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4095873A/example-7")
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
