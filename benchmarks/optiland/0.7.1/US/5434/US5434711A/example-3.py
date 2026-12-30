"""Zoom lens, 4 elements, 39.18 to 102 mm, f/4 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (4.02, 19.26, 9.41),
    2: (12.31, 10.96, 32.09),
    3: (16.03, 7.25, 54.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -6.24791e-06, -2.40622e-08, 9.44113e-11),
    5: (0.0, -0.000167365, -2.80221e-07, -2.75681e-08),
    6: (0.0, -3.48976e-05, -2.91059e-07, 1.86744e-09),
    8: (0.0, -3.35516e-05, 8.39274e-08, -3.19973e-10),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-162.515, 1.5, 1.58547),  # 1
        (80.541, 3.48, None),
        (17.385, 4.03, 1.48749),
        (130.27, d4, None),
        (-25.887, 7.0, 1.56907),  # 5
        (-12.931, d6, None),
        (-14.393, 1.5, 1.72916),
        (-72.937, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434711A/example-3")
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
