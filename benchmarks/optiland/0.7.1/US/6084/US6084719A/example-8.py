"""Zoom projection lens, 12 elements, 24.22 to 25.83 mm. Optiland 0.7.1.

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

POSITIONS = {  # d4, d15, d23
    1: (31.79, 2.04, 4.020478),
    2: (27.77, 6.06, 4.022565),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.261267, -1.08731e-07, -4.87427e-09, 3.92883e-12, -2.45537e-15),
}  # fmt: skip


def rows(d4, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (55.304, 4.5, 1.49375),  # 1
        (32.51, 9.81, None),
        (55.996, 3.25, 1.60548),
        (26.593, d4, None),
        (32.722, 2.5, 1.51825),  # 5
        (22.695, 13.56, None),
        (57.971, 12.5, 1.81078),
        (-25.981, 2.5, 1.59911),
        (-572.163, 3.01, None),
        (INF, 18.06, None),  # 10
        (-34.963, 2.6, 1.81264),
        (88.244, 10.65, 1.62508),
        (-40.99, 0.2, None),
        (-798.156, 6.35, 1.66152),
        (-66.036, d15, None),  # 15
        (135.725, 7.2, 1.62555),
        (-104.201, 6.05, None),
        (-38.759, 3.0, 1.81264),
        (-66.512, 0.2, None),
        (74.791, 11.25, 1.60548),  # 20
        (-132.007, 20.0, None),
        (INF, 5.6, 1.49296),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084719A/example-8")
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
print(json.dumps(out))
