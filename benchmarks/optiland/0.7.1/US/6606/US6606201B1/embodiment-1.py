"""Zoom lens for a projector, 13 elements, 40 to 29 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d26
    1: (4.19, 0.722, 22.788, 6.998061),
    2: (7.695, 6.981, 13.023, 6.998542),
    3: (13.94, 13.459, 0.3, 6.998962),
}


def rows(d4, d8, d13, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (94.184, 2.5, 1.62041),  # 1
        (34.818, 12.068, None),
        (-75.764, 2.5, 1.618),
        (130.766, d4, None),
        (-157.615, 3.809, 1.717),  # 5
        (-59.242, 13.588, None),
        (86.24, 4.273, 1.68893),
        (-380.754, d8, None),
        (116.886, 3.663, 1.744),
        (-361.0, 2.669, None),  # 10
        (-118.455, 2.5, 1.7552),
        (77.083, 5.433, 1.62041),
        (-67.283, d13, None),
        (25.61, 6.362, 1.717),
        (45.578, 2.886, 1.61293),  # 15
        (19.824, 10.794, None),
        (-30.59, 2.5, 1.80518),
        (109.876, 4.467, None),
        (-117.806, 4.644, 1.62041),
        (-34.935, 0.3, None),  # 20
        (208.662, 5.472, 1.713),
        (-62.599, 0.3, None),
        (55.861, 6.574, 1.717),
        (-447.98, 2.0, None),
        (INF, 28.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606201B1/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
