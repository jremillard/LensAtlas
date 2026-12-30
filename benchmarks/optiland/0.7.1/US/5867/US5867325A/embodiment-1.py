"""Wide-angle zoom lens for a compact camera, 10 elements, 28.8 to 80.6862 mm, f/3.54 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d19
    1: (19.1553, 9.7465, 12.9019),
    2: (10.2316, 6.843, 25.7915),
    3: (1.9211, 4.4726, 51.8792),
}


def rows(d4, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (998.8858, 1.409, 1.79668),  # 1
        (17.5826, 4.681, None),
        (21.8995, 3.842, 1.80458),
        (43.0166, d4, None),
        (27.7367, 3.842, 1.5168),  # 5
        (-26.015, 1.281, 1.86074),
        (-43.9216, 2.561, None),
        (13.8897, 3.051, 1.58913),
        (76.7671, 0.837, None),
        (-86.9191, 1.025, 1.80384),  # 10
        (14.9793, 0.897, None),
        (26.704, 4.007, 1.62606),
        (-14.4413, 1.281, 1.79668),
        (-25.3154, 0.64, None),
        (INF, d15, None),  # 15
        (-54.3114, 2.305, 1.58144),
        (-19.4416, 4.07, None),
        (-12.6007, 1.537, 1.77279),
        (-104.8258, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5867325A/embodiment-1")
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
