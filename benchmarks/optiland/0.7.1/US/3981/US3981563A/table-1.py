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
    (2.9788, 0.185, 1.6968),  # 1
    (9.151, 0.0039, None),
    (1.6948, 0.0818, 1.618),
    (0.5521, 0.2531, None),
    (1.8573, 0.06, 1.618),  # 5
    (0.6791, 0.14, None),
    (18.8399, 0.3053, 1.7557),
    (-4.6715, 0.005, None),
    (1.0595, 0.0633, 1.785),
    (0.6401, 0.1039, None),  # 10
    (0.8793, 0.3134, 1.7003),
    (-3.0738, 0.1143, 1.5725),
    (-2.2163, 0.1552, None),
    (30.7729, 0.0678, 1.80518),
    (1.2956, 0.0569, None),  # 15
    (32.9072, 0.1171, 1.618),
    (-0.9373, 0.0039, None),
    (-6.8533, 0.05, 1.765),
    (1.0961, 0.2027, 1.60311),
    (-1.0057, 1.75, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3981563A/table-1")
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
