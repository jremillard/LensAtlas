"""Camera lens, 6 elements, 100 to 100.44 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (3.53, 83.19245),
    2: (5.88, 80.40955),
}


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (55.132, 11.18, 1.6214),  # 1
        (-224.47, 14.81, None),
        (-47.446, 3.53, 1.7174),
        (71.402, 14.86, None),
        (-61.164, 5.88, 1.72),  # 5
        (-24.427, d6, None),
        (-21.273, 2.35, 1.5407),
        (58.824, 11.76, 1.72),
        (-66.968, 0.12, None),
        (-1226.0, 5.88, 1.6935),  # 10
        (-72.0, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4214814A/embodiment-2")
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
print(json.dumps(out))
