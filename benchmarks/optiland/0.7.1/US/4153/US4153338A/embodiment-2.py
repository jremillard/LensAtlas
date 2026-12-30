"""Zoom lens, 9 elements, 1 to 1.92547 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d17
    1: (1.38205, 1.1916),
    2: (0.64136, 1.42563),
    3: (0.0986, 1.7558),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (1.8793, 0.05, 1.6583),  # 1
        (0.6982, 0.3611, None),
        (-5.1364, 0.0556, 1.7725),
        (1.7429, 0.0053, None),
        (1.1355, 0.1828, 1.66998),  # 5
        (-8.5441, d6, None),
        (2.2816, 0.0833, 1.6515),
        (-6.4978, 0.0042, None),
        (1.0444, 0.0833, 1.618),
        (5.5636, 0.0042, None),  # 10
        (0.7455, 0.2083, 1.58913),
        (-1.5988, 0.0417, 1.5927),
        (0.7992, 0.1389, None),
        (-2.2505, 0.0417, 1.7495),
        (0.6741, 0.0722, None),  # 15
        (2.805, 0.0833, 1.60342),
        (-0.8461, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4153338A/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
