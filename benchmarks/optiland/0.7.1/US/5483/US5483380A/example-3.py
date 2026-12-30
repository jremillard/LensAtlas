"""Zoom lens, 9 elements, 28.51 to 60 mm, f/3.58 to 7.53. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (9.082, 5.308845),
    2: (4.927, 16.23047),
    3: (1.491, 35.239522),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-25.388, 1.32, 1.65844),  # 1
        (-156.695, 1.8, None),
        (19.75, 2.94, 1.60342),
        (-146.97, 1.72, None),
        (-15.786, 1.22, 1.801),  # 5
        (35.907, 0.11, None),
        (41.019, 4.42, 1.58913),
        (-13.393, 0.1, None),
        (18.228, 3.8, 1.57099),
        (-11.757, 1.2, 1.7859),  # 10
        (-34.27, 0.8, None),
        (INF, d12, None),
        (-49.372, 3.3, 1.6393),
        (-12.43, 0.1, None),
        (-15.452, 1.2, 1.65844),  # 15
        (-152.47, 4.94, None),
        (-9.446, 1.8, 1.6968),
        (-31.784, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5483380A/example-3")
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
