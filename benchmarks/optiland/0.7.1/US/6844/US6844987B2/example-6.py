"""Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (7.42, 6.97),
    2: (3.45, 17.44),
    3: (0.69, 31.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.026407, -0.00020858, 9.7999e-06, -1.1394e-06, 5.1362e-08, -8.2813e-10),
    4: (0.326841, 9.9264e-05, -3.8859e-06, 6.8681e-07, -5.31e-08, 1.3442e-09),
    8: (1.3154, 2.9828e-05, -3.2397e-07, -4.7304e-09, 5.1619e-10, -4.3113e-12),
    9: (0.88774, -5.4506e-05, 1.6221e-07, -3.0028e-08, 5.5189e-10, -2.935e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-15.0, 0.9, 1.72825),  # 1
        (14.617, 0.15, None),
        (12.104, 3.0, 1.68893),
        (-15.304, 3.3, None),
        (-187.376, 1.0, 1.84666),  # 5
        (17.478, 3.6, 1.72342),
        (-13.473, d7, None),
        (-62.488, 3.1, 1.5247),
        (-22.448, 4.15, None),
        (-9.827, 1.3, 1.7725),  # 10
        (-121.751, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844987B2/example-6")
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
