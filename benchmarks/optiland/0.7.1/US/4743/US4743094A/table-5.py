"""Telescope 1 m f/7.5 with two paraboloid mirrors, corrected for five wavelengths. Optiland 0.7.1.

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

ASPHERES = {  # surface: K
    1: (-1.0,),
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-400.0, -187.5, "mirror"),  # 1
    (-25.0, 187.5, "mirror"),
    (INF, 281.45, None),
    (43.3125, 1.5, 1.435),
    (-48.1625, 0.2437, None),  # 5
    (-46.3063, 0.8312, 1.65426),
    (-582.6437, 64.0938, None),
    (13.5438, 1.3312, 1.435),
    (-28.8875, 0.2563, None),
    (-53.8, 0.75, 1.65426),  # 10
    (57.025, 13.125, None),
    (-6.4438, 0.5, 1.65426),
    (-7.7562, 17.22479, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4743094A/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
