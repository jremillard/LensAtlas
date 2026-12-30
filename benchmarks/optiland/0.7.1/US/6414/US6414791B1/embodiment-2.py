"""Zoom lens, 13 elements, 7.7 to 21.83 mm, f/2 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d8, d14, d25, d33
    1: (39.53, 1.49, 1.06, 2.026647),
    2: (19.03, 12.68, 10.38, 2.031178),
    3: (3.57, 7.61, 30.91, 2.062122),
}


def rows(d8, d14, d25, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (-77.776, 1.83, 1.80518),  # 1
        (-25.186, 0.15, None),
        (-72.09, 0.6, 1.883),
        (10.635, 20.02, None),
        (INF, 6.53, None),  # 5
        (-17.316, 2.28, 1.834),
        (-12.117, 0.8, 1.48749),
        (-29.752, d8, None),
        (-16.89, 1.4, 1.60342),
        (-19.588, 0.15, None),  # 10
        (-225.635, 3.62, 1.497),
        (-40.744, 0.16, None),
        (143.29, 3.53, 1.497),
        (-93.501, d14, None),
        (20.469, 9.6, 1.497),  # 15
        (-118.264, 0.38, None),
        (79.804, 3.25, 1.48749),
        (-187.608, 0.95, None),
        (-65.602, 1.3, 1.7725),
        (90.168, 1.21, None),  # 20
        (63.318, 1.2, 1.834),
        (11.129, 9.2, 1.60311),
        (-21.899, 0.4, None),
        (-18.428, 1.0, 1.7859),
        (-71.127, d25, None),  # 25
        (INF, 1.6, 1.51633),
        (INF, 4.0, None),
        (INF, 0.81, 1.55),
        (INF, 1.6, 1.52),
        (INF, 20.0, 1.58913),  # 30
        (INF, 0.57, 1.55),
        (INF, 0.8, 1.51633),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414791B1/embodiment-2")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
