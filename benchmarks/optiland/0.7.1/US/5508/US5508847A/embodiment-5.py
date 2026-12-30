"""Zoom lens, 13 elements, 102.5 to 292 mm, f/4.56 to 6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d13, d21, d25
    1: (2.4471, 20.5138, 25.7976, 27.7352, 35.97208),
    2: (29.818, 24.8355, 9.6483, 12.1918, 64.77676),
    3: (46.0605, 27.4001, 3.0073, 0.0258, 81.86935),
}


def rows(d5, d9, d13, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (170.667, 2.0, 1.80218),  # 1
        (63.76, 7.5, 1.49782),
        (-394.822, 0.2, None),
        (60.429, 7.2, 1.49782),
        (751.098, d5, None),  # 5
        (78.889, 2.0, 1.75692),
        (20.093, 0.5, None),
        (20.338, 3.6, 1.80458),
        (41.659, d9, None),
        (-25.133, 2.0, 1.77279),  # 10
        (-33.52, 0.7, None),
        (-24.944, 2.3, 1.80458),
        (-24.652, d13, None),
        (59.084, 2.5, 1.86074),
        (38.754, 3.0, None),  # 15
        (-2587.516, 4.0, 1.5186),
        (-84.303, 0.5, None),
        (44.573, 4.8, 1.56384),
        (-36.479, 0.5, None),
        (-33.32, 1.5, 1.6727),  # 20
        (-48.198, d21, None),
        (-132.405, 2.5, 1.80458),
        (-33.558, 0.5, None),
        (-32.874, 1.8, 1.80411),
        (46.284, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5508847A/embodiment-5")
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
