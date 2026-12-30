"""Zoom lens, 9 elements, 36.023 to 68.795 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d18
    1: (32.883, 43.093994),
    2: (14.14, 52.404025),
    3: (0.083, 65.730904),
}


def rows(d6, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (43.524, 1.5, 1.713),  # 1
        (26.068, 4.9, None),
        (98.49, 2.3, 1.6968),
        (34.319, 11.4, None),
        (33.114, 3.8, 1.80518),  # 5
        (43.047, d6, None),
        (38.412, 5.0, 1.62041),
        (-273.441, 0.1, None),
        (301.136, 2.4, 1.62041),
        (-777.16, 2.5, None),  # 10
        (20.877, 5.6, 1.62041),
        (53.182, 3.0, None),
        (-125.912, 2.5, 1.80518),
        (20.055, 2.9, None),
        (-157.736, 3.3, 1.62588),  # 15
        (-31.259, 0.1, None),
        (58.587, 2.5, 1.62588),
        (168.201, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4155629A/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
