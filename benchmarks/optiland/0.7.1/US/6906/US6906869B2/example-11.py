"""Zoom lens, 8 elements, 28.981 to 108.284 mm, f/4.96 to 13.6. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (13.44, 6.757484),
    2: (5.5, 33.607861),
    3: (1.42, 85.132974),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-4.668, 0.00014462, 6.61037e-07, 1.17448e-08, -1.23594e-10),
    11: (-52.948, -3.73259e-05, 1.30497e-06, -1.00828e-08, 7.86467e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-20.316, 1.41, 1.804),  # 1
        (1210.168, 0.2, None),
        (37.277, 2.0, 1.58423),
        (78.092, 0.98, None),
        (-107.095, 1.2, 1.804),  # 5
        (35.696, 4.25, 1.48749),
        (-19.642, 0.2, None),
        (27.082, 4.46, 1.497),
        (-15.325, 1.0, None),
        (INF, d10, None),  # 10
        (-40.229, 2.0, 1.58423),
        (-39.604, 0.2, None),
        (-229.338, 2.3, 1.54814),
        (-34.679, 4.26, None),
        (-10.5, 1.6, 1.741),  # 15
        (-99.999, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906869B2/example-11")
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
