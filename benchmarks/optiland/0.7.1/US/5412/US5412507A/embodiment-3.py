"""Zoom lens, 17 elements, 36 to 102 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d29
    1: (2.8132, 17.0438, 9.2204, 37.99783),
    2: (14.8108, 9.1976, 5.0689, 46.884483),
    3: (25.7954, 1.986, 1.296, 54.181336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (18.3962, 3.3398e-06, -1.9602e-10, -7.8904e-12, 1.3752e-13),
    28: (-8.6563, -1.995e-06, 5.1139e-09, -3.0096e-11, 6.8708e-14),
}  # fmt: skip


def rows(d5, d14, d20, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (144.113, 2.5, 1.84666),  # 1
        (67.826, 10.5, 1.64),
        (-364.797, 0.1, None),
        (40.616, 6.0, 1.64),
        (75.574, d5, None),  # 5
        (82.175, 1.5, 1.713),
        (24.525, 6.75, None),
        (-32.141, 1.6, 1.84042),
        (20.629, 3.0, 1.64831),
        (45.237, 0.5, None),  # 10
        (43.655, 6.3, 1.80458),
        (-23.037, 0.3, None),
        (-21.985, 1.5, 1.90265),
        (-143.16, d14, None),
        (64.067, 10.0, 1.5168),  # 15
        (-19.537, 1.6, 1.79631),
        (-88.675, 0.1, None),
        (51.289, 7.0, 1.5168),
        (-53.235, 1.6, 1.80384),
        (-110.016, d20, None),  # 20
        (160.677, 11.0, 1.713),
        (-24.301, 1.8, 1.79631),
        (-49.907, 0.5, None),
        (32.995, 7.0, 1.64),
        (-373.76, 5.45, None),  # 25
        (-49.791, 1.8, 1.84042),
        (34.181, 6.1, None),
        (62.042, 3.6, 1.62041),
        (-1435.177, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5412507A/embodiment-3")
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
