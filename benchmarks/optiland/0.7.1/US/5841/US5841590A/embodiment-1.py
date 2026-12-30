"""Camera lens, 8 elements, 105 to 112 mm, f/2.83. Optiland 0.7.1.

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

POSITIONS = {  # d14, d16
    1: (4.20977, 69.467604),
    2: (8.14357, 54.761916),
    3: (2.19293, 78.450878),
}


def rows(d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (185.3082, 4.0, 1.60311),  # 1
        (-163.2324, 0.1, None),
        (33.0757, 7.0, 1.49782),
        (84.3311, 2.3, None),
        (-282.0428, 1.8, 1.548139),  # 5
        (39.4465, 6.6, None),
        (INF, 6.5, None),
        (-29.4505, 1.8, 1.61293),
        (-223.1023, 7.5, 1.6935),
        (-37.4314, 0.1, None),  # 10
        (392.7974, 4.5, 1.65844),
        (-76.2736, 6.2824, None),
        (-247.6209, 5.0, 1.723421),
        (-52.9649, d14, None),
        (-40.5667, 2.0, 1.61293),  # 15
        (-1871.6154, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5841590A/embodiment-1")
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
