"""Zoom lens, 7 elements, 39.9 to 142.4997 mm, f/4.81 to 12.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (1.3, 15.2466, 10.458),
    2: (9.2905, 4.65, 48.2075),
    3: (15.2593, 0.8, 72.3404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (3.2765, 3.8346e-05, 2.0445e-06, -9.3991e-08, 1.9801e-09),
    9: (-1.1783, 5.3079e-05, 2.6706e-06, -1.342e-07, 2.7919e-09),
    10: (-8.5543, 4.4155e-05, 1.2498e-06, -2.4458e-08, 1.3426e-10),
    11: (-9.0674, -7.008e-05, 1.546e-06, -2.628e-08, 9.2325e-11),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (34.1152, 3.05, 1.497),  # 1
        (-38.8093, 0.8, 1.64769),
        (-87.9852, d3, None),
        (-16.0834, 0.8, 1.83481),
        (-109.4293, 2.55, 1.57501),  # 5
        (-25.9862, 4.25, None),
        (INF, 1.0, None),
        (43.0909, 2.1, 1.5145),
        (-17.4891, d9, None),
        (-98.1684, 2.5, 1.68893),  # 10
        (-27.5042, 3.55, None),
        (-11.2732, 1.0, 1.804),
        (-172.7671, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577452B2/embodiment-6")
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
