"""Zoom lens, 17 elements, 29 to 102 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d18, d30
    1: (INF, 1.15591, 21.87071, 11.97487, 37.99217),
    2: (INF, 21.97167, 9.69582, 3.334, 61.34587),
    3: (INF, 52.3214, 0.86248, 4.98721, 88.37687),
    4: (811.7554, 1.15591, 22.86712, 10.97846, 37.99796),
    5: (1405.3091, 21.97167, 10.36319, 2.66663, 61.35165),
    6: (2865.2578, 52.3214, 1.49373, 4.35597, 88.38261),
    7: (415.8415, 1.15591, 23.72175, 10.12383, 38.01177),
    8: (392.4877, 21.97167, 11.76692, 1.2629, 61.40104),
    9: (342.2873, 52.3214, 4.47978, 1.36991, 88.56586),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0766, -6.9203e-06, -7.9442e-09, -8.6125e-11, 5.5437e-15),
    11: (-0.7361, 1.5919e-06, 1.2072e-08, 4.2592e-11, 7.4253e-14),
}  # fmt: skip


def rows(d5, d12, d18, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (209.1994, 2.0, 1.804581),  # 1
        (123.3916, 8.0, 1.49782),
        (-344.5143, 0.1, None),
        (56.5074, 5.4, 1.49782),
        (93.2641, d5, None),  # 5
        (109.125, 1.7, 1.772789),
        (15.6692, 10.6649, None),
        (60.4809, 7.0, 1.74),
        (-25.6142, 1.4, 1.772789),
        (115.3664, 4.5, None),  # 10
        (-26.1284, 2.0, 1.772789),
        (-37.389, d12, None),
        (INF, 2.5, None),
        (-1254.9023, 4.5, 1.51823),
        (-47.1898, 0.1, None),  # 15
        (62.0105, 10.0, 1.58913),
        (-30.895, 2.0, 1.79504),
        (-89.4354, d18, None),
        (47.1402, 5.0, 1.51823),
        (716.9156, 1.0, None),  # 20
        (132.5979, 4.5, 1.5168),
        (-106.3722, 1.6, 1.796681),
        (59.7794, 10.0, None),
        (443.3049, 1.7, 1.834),
        (39.5548, 9.0, 1.531721),  # 25
        (-38.1373, 0.1, None),
        (74.7573, 5.0, 1.5168),
        (-164.5801, 3.2, None),
        (-37.2162, 2.0, 1.772789),
        (-82.4474, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5930051A/embodiment-1")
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
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_9"] = focus(lens)
print(json.dumps(out))
