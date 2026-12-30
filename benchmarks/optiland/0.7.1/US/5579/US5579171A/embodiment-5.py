"""Zoom lens, 14 elements, 36 to 103 mm, f/3.5 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d7, d15, d22, d28
    1: (2.2259, 14.4025, 3.0662, 41.084643),
    2: (23.2943, 2.0142, 1.1565, 59.099911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -4.962e-06, -8.283e-08, 4.416e-10, -1.612e-12),
}  # fmt: skip


def rows(d7, d15, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (INF, 2.0, 1.52216),  # 1
        (INF, 0.8, None),
        (110.4865, 1.5, 1.860741),
        (57.284, 8.0, 1.518601),
        (-131.9844, 0.1, None),  # 5
        (33.7652, 3.8, 1.651599),
        (56.511, d7, None),
        (52.5915, 0.03, 1.49712),
        (53.989, 1.47, 1.670249),
        (12.7492, 5.1, None),  # 10
        (-25.4131, 1.1, 1.748099),
        (33.344, 2.3, 1.860741),
        (165.5122, 0.1, None),
        (26.8066, 1.9, 1.804581),
        (49.1895, d15, None),  # 15
        (INF, 1.0, None),
        (47.9463, 3.5, 1.518601),
        (-40.6059, 0.1, None),
        (20.877, 6.2, 1.50137),
        (-21.796, 3.0, 1.80384),  # 20
        (64.2939, 5.6, None),
        (INF, d22, None),
        (-2621.4777, 4.5, 1.65844),
        (-23.2791, 0.1, None),
        (77.4828, 3.3, 1.622801),  # 25
        (-53.6723, 2.4, None),
        (-19.2976, 1.2, 1.79631),
        (-219.1863, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579171A/embodiment-5")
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
print(json.dumps(out))
