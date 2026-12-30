"""Afocal wide angle attachment for a laser projector, 5 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-665.0, 10.0, 1.6522),  # 1
    (46.0, 8.0, 1.6225),
    (-65.0, 10.0, None),
    (66.0, 8.0, 1.6225),
    (-489.0, 5.0, None),  # 5
    (31.0, 8.0, 1.6225),
    (727.0, 15.0, 1.6241),
    (18.0, 26.0, None),
    (164.0, 3.0, 1.7343),
    (20.0, 6.0, 1.6254),  # 10
    (-37.0, 0.1, None),
    (24.0, 4.0, 1.6225),
    (-156.0, 0.1, None),
    (13.0, 3.0, 1.6225),
    (33.0, 2.0, None),  # 15
    (-57.0, 3.0, 1.6241),
    (8.0, 6.0, 1.5749),
    (18.0, 10.0, None),
    (19.0, 7.0, 1.5749),
    (-832.0, 10.0, None),  # 20
    (25.0, 5.0, 1.7343),
    (104.0, 4.0, None),
    (-17.0, 2.0, 1.6522),
    (-307.0, 12.0, None),
    (-21.0, 2.0, 1.5187),  # 25
    (-50.0, 10.0, None),
    (-24.0, 2.0, 1.5187),
    (-40.0, 150.0474, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5694180A/appendix")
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
out["f_stage1"] = focal_length(build(ROWS[0:8]))
out["f_stage2"] = focal_length(build(ROWS[8:28]))
print(json.dumps(out))
