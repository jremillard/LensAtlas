"""Zoom lens, 13 elements, 70 to 210 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d22
    1: (0.486, 30.764, 23.143, 41.21),
    2: (47.965, 0.183, 6.246, 41.21),
}


def rows(d5, d11, d14, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (102.056, 2.0, 1.80491),  # 1
        (65.2, 9.0, 1.48741),
        (-1440.0, 0.1, None),
        (96.0, 6.0, 1.48744),
        (-1555.673, d5, None),  # 5
        (-914.793, 2.8, 1.7552),
        (-73.0, 1.0, 1.77279),
        (51.0, 4.2, None),
        (-53.7, 1.0, 1.6516),
        (40.0, 3.5, 1.80518),  # 10
        (174.433, d11, None),
        (130.0, 5.2, 1.65844),
        (-33.3, 1.2, 1.80518),
        (-72.663, d14, None),
        (36.1, 5.3, 1.62041),  # 15
        (506.153, 1.9, None),
        (-210.0, 2.0, 1.80518),
        (481.79, 46.6, None),
        (-20.35, 2.3, 1.76684),
        (-37.829, 0.2, None),  # 20
        (95.0, 5.0, 1.53172),
        (-83.305, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4641928A/embodiment-6")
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
print(json.dumps(out))
