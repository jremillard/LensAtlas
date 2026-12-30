"""Camera lens, 8 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.1296, 0.0364, 1.69761),  # 1
    (0.4729, 0.259, None),
    (0.7076, 0.5023, 1.80518),
    (0.4695, 0.0364, None),
    (0.6083, 0.151, 1.713),  # 5
    (-0.4066, 0.0221, 1.57501),
    (2.3195, 0.0651, None),
    (2.5654, 0.039, 1.4645),
    (0.5082, 0.5101, 1.689),
    (-0.3624, 0.0299, 1.85544),  # 10
    (-0.723, 0.337, None),
    (-0.4369, 0.1028, 1.62041),
    (-1.4955, 0.3109, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3833290A/example-6")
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
