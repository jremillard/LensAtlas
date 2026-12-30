"""Telephoto lens, 8 elements, 100 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14
    1: (19.6181, 7.2647, 47.485688),
    2: (21.6039, 2.1367, 50.628943),
}


def rows(d6, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (144.4586, 2.9054, 1.497),  # 1
        (-81.4129, 0.3106, None),
        (26.7945, 4.3918, 1.43389),
        (-87.9322, 1.161, None),
        (-83.218, 1.6889, 1.8044),  # 5
        (184.2057, d6, None),
        (-85.1515, 1.4686, 1.80518),
        (-22.7746, 0.8263, 1.6134),
        (20.4856, 1.4433, None),
        (-239.0739, 0.8262, 1.57309),  # 10
        (183.2627, d11, None),
        (58.0617, 0.8145, 1.62004),
        (34.5908, 2.1649, 1.618),
        (-59.4044, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4573770A/embodiment-1")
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
