"""Zoom lens, 12 elements, 38.6216 to 121.2835 mm, f/4.3 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d11, d15, d21
    1: (1.875, 2.008, 4.984, 2.633, 15.8165, 9.3936),
    2: (11.4665, 3.0822, 2.8356, 3.7072, 9.2173, 27.4144),
    3: (18.263, 3.875, 1.25, 4.5, 5.2833, 46.5512),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.0735e-05, -1.4067e-07, 1.715e-09, -1.1957e-11),
}  # fmt: skip


def rows(d3, d6, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (53.8881, 4.5, 1.5186),  # 1
        (-42.1559, 1.25, 1.86074),
        (-74.9785, d3, None),
        (-43.4086, 1.0, 1.835),
        (38.7159, 3.125, 1.7552),  # 5
        (-50.5735, d6, None),
        (-17.6648, 1.0, 1.835),
        (33.1885, 2.25, 1.78472),
        (-97.6276, d9, None),
        (58.4907, 2.125, 1.5168),  # 10
        (-25.0518, d11, None),
        (INF, 2.25, None),
        (32.8252, 3.75, 1.5186),
        (-12.1264, 1.125, 1.80458),
        (-23.6794, d15, None),  # 15
        (-348.2167, 3.375, 1.86074),
        (-25.688, 0.606, None),
        (-58.3512, 1.25, 1.8061),
        (97.0929, 4.952, None),
        (-13.7701, 1.375, 1.835),  # 20
        (-115.8357, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5717526A/embodiment-5")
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
