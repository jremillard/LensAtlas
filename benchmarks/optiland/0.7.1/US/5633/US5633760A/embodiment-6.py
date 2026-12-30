"""Zoom lens, 7 elements, 28.382 to 54.881 mm, f/4.1 to 8. Optiland 0.7.1.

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
    1: (13.2903, 6.72892),
    2: (7.2675, 20.784934),
    3: (3.3906, 38.280625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (6.544, 3.391e-05, -1.54e-07, 3.361e-09, -2.976e-11),
    11: (1.274, 3.779e-05, 1.243e-07, -7.186e-10, 2.901e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-60.063, 1.507, 1.7424),  # 1
        (42.7585, 5.0232, None),
        (25.0281, 4.1441, 1.6727),
        (-29.8529, 0.7535, None),
        (-13.984, 1.2558, 1.72342),  # 5
        (14.381, 3.0139, 1.5168),
        (-17.4678, 0.1256, None),
        (35.77, 2.5116, 1.48749),
        (-15.556, 1.5069, None),
        (INF, d10, None),  # 10
        (-27.7559, 3.3907, 1.7424),
        (-20.4938, 5.2744, None),
        (-10.6266, 1.2558, 1.62041),
        (-74.4547, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-6")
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
