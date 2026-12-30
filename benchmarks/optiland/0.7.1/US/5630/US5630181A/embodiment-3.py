"""Zoom lens, 11 elements, 39.008 to 153.979 mm, f/4.54 to 10.99. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d11, d15, d21
    1: (2.1456, 4.2449, 2.6968, 17.4965, 7.929062),
    2: (12.7395, 2.3726, 4.5692, 9.7233, 27.87021),
    3: (24.2747, 1.8932, 5.0485, 2.0194, 65.54011),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (49.8824, 4.291, 1.48749),  # 1
        (-41.6032, 1.388, 1.84666),
        (-69.794, d3, None),
        (-32.6638, 1.01, 1.835),
        (19.4609, 1.01, None),  # 5
        (18.844, 2.651, 1.80518),
        (-56.2625, 0.505, None),
        (-22.0164, 1.01, 1.835),
        (-141.5164, d9, None),
        (-2309.8481, 2.019, 1.48749),  # 10
        (-20.0017, d11, None),
        (INF, 2.272, None),
        (29.1795, 4.418, 1.48749),
        (-11.3672, 1.262, 1.84666),
        (-19.6237, d15, None),  # 15
        (-48.891, 3.408, 1.84666),
        (-19.7867, 1.704, None),
        (-22.423, 1.262, 1.835),
        (-81.3421, 4.039, None),
        (-14.8022, 1.515, 1.7725),  # 20
        (-65.9694, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5630181A/embodiment-3")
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
