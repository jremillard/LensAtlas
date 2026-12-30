"""Zoom lens, 14 elements, 12.88 to 63 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.64  # no value depends on it

POSITIONS = {  # d5, d11, d14, d29
    1: (1.65, 48.38, 2.51, 0.0),
    2: (28.51, 18.87, 5.15, 0.0),
    3: (44.04, 3.65, 4.84, 0.0),
}


def rows(d5, d11, d14, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (113.0, 2.9, 1.834),  # 1
        (51.7, 16.55, 1.48749),
        (-511.003, 0.15, None),
        (49.229, 14.1, 1.497),
        (600.0, d5, None),  # 5
        (129.576, 1.7, 1.816),
        (16.0, 7.51, None),
        (-57.456, 1.5, 1.618),
        (39.113, 0.1, None),
        (27.915, 5.3, 1.80518),  # 10
        (171.423, d11, None),
        (-22.703, 1.5, 1.6968),
        (68.381, 3.55, 1.66998),
        (-120.6, d14, None),
        (INF, 1.0, None),  # 15
        (71.903, 4.6, 1.84666),
        (-40.836, 6.93, None),
        (-23.707, 1.8, 1.834),
        (35.349, 6.65, 1.618),
        (-35.349, 2.9, None),  # 20
        (40.768, 7.15, 1.497),
        (-40.768, 0.1, None),
        (36.0, 2.0, 1.84666),
        (18.86, 3.86, None),
        (23.205, 6.7, 1.60311),  # 25
        (-254.587, 17.96, None),
        (INF, 30.0, 1.60342),
        (INF, 16.2, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5889619A/embodiment-2")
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
