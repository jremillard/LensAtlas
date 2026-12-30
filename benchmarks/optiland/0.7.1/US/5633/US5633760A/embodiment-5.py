"""Zoom lens, 7 elements, 28.382 to 54.88 mm, f/4.1 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (14.4189, 6.784876),
    2: (7.7096, 21.665618),
    3: (3.3908, 40.187625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (5.554, 2.429e-05, -1.231e-07, 2.4e-09, -1.356e-11),
    11: (1.522, 3.224e-05, 1.738e-07, -1.907e-09, 3.314e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-74.8662, 1.507, 1.7424),  # 1
        (35.7972, 4.5209, None),
        (22.5756, 4.6465, 1.6727),
        (-40.4158, 0.8163, None),
        (-15.4795, 1.7581, 1.72342),  # 5
        (14.2133, 3.2651, 1.5168),
        (-17.7787, 0.1256, None),
        (31.1862, 2.6372, 1.48749),
        (-17.2774, 1.5069, None),
        (INF, d10, None),  # 10
        (-29.4068, 3.3907, 1.7424),
        (-19.0991, 4.2697, None),
        (-10.8762, 1.2558, 1.62041),
        (-113.4903, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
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
