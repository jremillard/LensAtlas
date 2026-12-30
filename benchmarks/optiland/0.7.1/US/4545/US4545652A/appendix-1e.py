"""Camera lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.889, 0.1018, 1.7206),  # 1
    (5.7732, 0.0012, None),
    (0.4361, 0.0971, 1.7927),
    (0.6812, 0.0318, None),
    (0.9417, 0.0237, 1.6942),  # 5
    (0.3065, 0.14, None),
    (INF, 0.1455, None),
    (-0.3464, 0.023, 1.7343),
    (7.4804, 0.103, 1.7923),
    (-0.6071, 0.0057, None),  # 10
    (-1.7485, 0.0877, 1.7923),
    (-0.565, 0.0026, None),
    (3.2936, 0.0567, 1.7479),
    (-2.6223, 0.709376, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4545652A/appendix-1e")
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
