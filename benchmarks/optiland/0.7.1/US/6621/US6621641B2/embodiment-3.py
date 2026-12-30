"""Camera lens, 9 elements, 16.66 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.83  # no value depends on it

ROWS = [  # radius, thickness, index
    (33.53, 5.66, 1.76376),  # 1
    (157.75, 0.2, None),
    (35.57, 3.05, 1.4744),
    (16.16, 7.21, None),
    (-75.06, 1.85, 1.49001),  # 5
    (17.14, 37.13, None),
    (INF, 24.98, None),
    (-802.4, 5.3, 1.50594),
    (-41.86, 0.2, None),
    (-352.77, 2.0, 1.84482),  # 10
    (40.75, 7.7, 1.497),
    (-72.43, 0.2, None),
    (64.43, 7.19, 1.603),
    (-48.21, 2.0, 1.84366),
    (-113.44, 0.2, None),  # 15
    (34.81, 6.1, 1.43425),
    (-150.86, 0.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.51633),
    (INF, 6.840203, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621641B2/embodiment-3")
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
# From surface 17, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[16:-1])
print(json.dumps(out))
