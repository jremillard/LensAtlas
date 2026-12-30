"""Camera lens, 8 elements, 0.998 mm, f/1.9. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (1.24093, 0.05, 1.5163),  # 1
    (0.55341, 0.509, None),
    (0.95487, 0.193, 1.7883),
    (-1.8969, 0.18, None),
    (-0.60451, 0.1, 1.7234),  # 5
    (-0.37761, 0.028, 1.6129),
    (1.08344, 0.06, None),
    (-2.65747, 0.028, 1.699),
    (1.26887, 0.124, 1.6968),
    (-0.8562, 0.01, None),  # 10
    (-3.54327, 0.08, 1.6204),
    (-0.96141, 0.01, None),
    (187.79343, 0.06, 1.6204),
    (-2.11797, 1.072, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4018512A/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
