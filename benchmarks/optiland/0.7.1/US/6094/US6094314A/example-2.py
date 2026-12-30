"""Zoom lens, 2 elements, 5.7 to 9 mm, f/2.8 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d8
    1: (29.5287, 8.89),
    2: (17.486, 9.22),
    3: (5.7525, 9.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1516737, 1.385374e-05, -1.697835e-08, -5.266036e-09, 3.782153e-11),
    4: (-1.295221, -0.001738955, 3.489194e-07, -9.707174e-06, 4.839873e-07),
    6: (-5.665858, 3.581239e-08, 6.469152e-11, 1.291338e-10, 0.0),
}  # fmt: skip


def rows(d2, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (49.6171, 2.0, 1.49241),  # 1
        (13.542063, d2, None),
        (INF, 2.488567, None),
        (-17.671258, 5.732219, 1.72342),
        (-6.190489, 2.742124, None),  # 5
        (71255.859478, 0.0, 1001.0),
        (INF, 1.5, 1.49241),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094314A/example-2")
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
