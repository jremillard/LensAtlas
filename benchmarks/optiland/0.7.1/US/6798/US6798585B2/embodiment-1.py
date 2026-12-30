"""Reference lens for an interferometer, F/0.6, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-86.207, 11.0, 1.77861),  # 1
    (-270.28, 6.5, None),
    (-1040.1, 15.5, 1.77861),
    (-154.41, 5.5, None),
    (-293.92, 9.4, 1.77861),  # 5
    (-205.75, 4.75, None),
    (121.35, 15.0, 1.77861),
    (249.55, 1.5, None),
    (74.513, 21.0, 1.77861),
    (146.8, 2.5, None),  # 10
    (37.453, 16.82, 1.77861),
    (36.429, 36.429, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6798585B2/embodiment-1")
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
