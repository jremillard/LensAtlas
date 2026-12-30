"""Zoom lens, 9 elements, 1 to 1.8889 mm. Optiland 0.7.1.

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
    1: (1.29136, 1.1939),
    2: (0.58547, 1.4291),
    3: (0.07186, 1.7523),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (1.7377, 0.0486, 1.6968),  # 1
        (0.679, 0.3506, None),
        (-2.7157, 0.0539, 1.757),
        (2.0895, 0.0053, None),
        (1.2351, 0.1775, 1.66998),  # 5
        (-3.8272, d6, None),
        (2.2116, 0.0833, 1.618),
        (-6.1865, 0.0042, None),
        (1.0978, 0.0833, 1.618),
        (6.0994, 0.0833, None),  # 10
        (0.7667, 0.2083, 1.618),
        (-1.5956, 0.0417, 1.62588),
        (0.8222, 0.1111, None),
        (-2.1127, 0.0417, 1.7495),
        (0.6815, 0.0722, None),  # 15
        (2.0557, 0.0833, 1.60342),
        (-0.8465, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4153338A/embodiment-1")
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
