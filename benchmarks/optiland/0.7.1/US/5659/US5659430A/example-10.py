"""Headset eyepiece with two half-silvered mirrors on thin shells, 10 mm, F/3.0. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.5  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 5.975, None),  # 1
    (INF, 0.337, 1.5163),
    (INF, 1.66, None),
    (-12.2885, 0.168, 1.5163),
    (-12.2885, 3.583, None),  # 5
    (-12.5161, 0.168, 1.5163),
    (-12.5161, -0.168, "mirror"),
    (-12.5161, -3.583, None),
    (-12.2885, -0.168, 1.5163),
    (-12.2885, 0.168, "mirror"),  # 10
    (-12.2885, 3.583, None),
    (-12.5161, 0.168, 1.5163),
    (-12.5161, 0.033, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5659430A/example-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
