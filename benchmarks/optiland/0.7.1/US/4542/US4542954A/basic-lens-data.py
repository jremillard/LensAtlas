"""Wide-angle long-wave infrared lens of salt crystals, 24 inches, f/3, 60 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (445.64518, 72.1791, 1.52502),  # 1
    (338.13242, 32.81599, None),
    (415.50653, 60.8442, 1.73916),
    (667.41835, 24.26086, None),
    (1977.45894, 74.11397, 1.73916),  # 5
    (-3742.13143, 23.9646, None),
    (INF, 165.58875, None),
    (1973.85193, 44.47095, 1.73916),
    (-3063.17396, 26.46761, None),
    (-3477.69663, 63.19116, 1.73916),  # 10
    (-547.08448, 3.39242, None),
    (-677.2195, 62.59741, 1.62023),
    (-1741.52293, 316.01126, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4542954A/basic-lens-data")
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
