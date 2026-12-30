"""Zoom lens of a hybrid camera with a beam splitter for its viewfinder, f = 3.4 to 7.4 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d2, d4
    1: (14.284, 0.3),
    2: (11.65, 1.264),
    3: (10.218, 2.043),
    4: (8.01, 3.684),
    5: (6.563, 5.229),
    6: (5.385, 7.002),
}


def rows(d2, d4):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (20.4791, 0.75, 1.88815),  # 1
        (6.6466, d2, None),
        (13.2967, 1.833, 1.83945),
        (-19.1063, d4, None),
        (INF, 3.24, None),  # 5
        (INF, 0.5, 1.51872),
        (INF, 3.637, None),
        (INF, 0.075, 1.6655),
        (INF, 0.7029, None),
        (5.777, 2.5168, 1.88815),  # 10
        (-6.71, 0.3, None),
        (-4.789, 0.81, 1.85504),
        (-46.715, 0.446, None),
        (INF, 0.5, 1.51354),
        (INF, 0.425, 1.53123),  # 15
        (INF, 0.03, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6556791B1/table-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["front_1_to_2"] = focal_length(build(table[0:2]))
out["front_3_to_4"] = focal_length(build(table[2:4]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["lens_3"] = None  # this program cannot calculate it
out["lens_4"] = None  # this program cannot calculate it
print(json.dumps(out))
