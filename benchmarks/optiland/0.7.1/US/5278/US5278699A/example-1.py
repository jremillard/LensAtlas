"""Zoom lens, 8 elements, 36.1 to 68 mm, f/4.6 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (7.61, 10.208288),
    2: (4.91, 21.557998),
    3: (3.05, 36.303395),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.6579924e-05, 1.8523552e-06, -1.0443598e-08),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (12.252, 2.15, 1.54072),  # 1
        (19.524, 1.54, None),
        (-11.734, 1.74, 1.84666),
        (-26.546, 0.5, None),
        (-53.292, 2.59, 1.53172),  # 5
        (-11.845, 0.1, None),
        (41.762, 2.8, 1.56732),
        (-8.05, 1.63, 1.834),
        (-16.685, d9, None),
        (-23.722, 2.29, 1.58547),  # 10
        (-13.547, 2.64, None),
        (-9.495, 1.33, 1.7725),
        (-19.558, 1.66, None),
        (-10.925, 1.44, 1.83481),
        (-23.115, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278699A/example-1")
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
