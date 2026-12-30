"""Camera lens, 6 elements, 85 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12
    1: (INF, 27.633, 38.206572),
    2: (747.8515, 14.9713, 50.8697),
}


def rows(d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (42.082, 8.8, 1.76684),  # 1
        (214.882, 0.2, None),
        (32.583, 7.8, 1.72),
        (61.173, 1.6, None),
        (112.4, 3.2, 1.7847),  # 5
        (21.331, d6, None),
        (-24.8, 2.4, 1.62588),
        (-104.881, 2.0, None),
        (-69.065, 5.0, 1.6935),
        (-30.448, 0.2, None),  # 10
        (87.287, 5.0, 1.76684),
        (-125.021, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812027A/embodiment-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
