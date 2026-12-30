"""Camera lens, 8 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (217.623, 6.17, 1.49782),  # 1
    (69.596, 9.2, None),
    (234.65, 4.75, 1.51454),
    (64.373, 12.02, None),
    (108.9, 23.57, 1.834),  # 5
    (-34888.149, 6.52, None),
    (91.838, 21.75, 1.788),
    (-269.731, 12.27, None),
    (-215.345, 5.0, 1.84666),
    (57.528, 9.77, 1.788),  # 10
    (79.998, 13.67, None),
    (-87.823, 10.6, 1.7725),
    (-62.057, 0.25, None),
    (182.638, 14.45, 1.816),
    (-229.152, 93.31269, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3938882A/example-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_a"] = focal_length(build(ROWS[0:4]))
out["f_b"] = focal_length(build(ROWS[0:8]))
print(json.dumps(out))
