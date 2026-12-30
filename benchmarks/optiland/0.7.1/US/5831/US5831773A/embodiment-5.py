"""Zoom lens, 11 elements, 0.92126 to 1.73881 mm, f/4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.046  # no value depends on it

POSITIONS = {  # object distance, d7, d20
    1: (INF, 1.72445, 2.19369),
    2: (INF, 0.44256, 2.87235),
    3: (INF, 0.07395, 3.2116),
    4: (37.9975, 1.79493, 2.194081),
    5: (57.699, 0.48979, 2.872766),
    6: (67.5498, 0.11449, 3.212124),
    7: (6.4874, 2.05653, 2.19932),
    8: (6.4874, 0.77465, 2.884751),
    9: (6.4874, 0.40604, 3.22849),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8404, 0.0483843, 0.00662965, 0.0117219, 0.00402415),
}  # fmt: skip


def rows(d7, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (3.6177, 0.1269, 1.804109),  # 1
        (0.919, 1.0448, None),
        (-10.0327, 0.1194, 1.804109),
        (1.4223, 0.3358, 1.5168),
        (2.833, 0.0758, None),  # 5
        (2.2351, 0.3731, 1.79504),
        (-12.3733, d7, None),
        (1.6424, 0.209, 1.58913),
        (-20.0567, 0.0075, None),
        (2.6478, 0.1642, 1.58913),  # 10
        (7.1155, 0.1119, None),
        (INF, 0.1119, None),
        (7.7041, 0.597, 1.5168),
        (-0.8629, 0.2537, 1.79631),
        (3.5508, 0.0522, None),  # 15
        (15.5955, 0.1306, 1.80384),
        (1.3408, 0.3731, 1.48749),
        (-1.5376, 0.0075, None),
        (-45.2286, 0.2015, 1.58913),
        (-2.0269, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831773A/embodiment-5")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_9"] = focus(lens)
print(json.dumps(out))
