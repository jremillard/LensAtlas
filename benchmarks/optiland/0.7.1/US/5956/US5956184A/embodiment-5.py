"""Zoom lens, 24 elements, 29 to 294 mm, f/4.09 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d22, d25, d35, d41
    1: (1.00494, 32.14688, 1.40816, 19.74295, 5.4802, 38.02178),
    2: (24.02269, 15.4067, 5.5932, 15.55791, 8.94567, 49.20398),
    3: (76.3483, 2.89593, 7.61291, 13.5382, 7.40119, 78.64763),
    4: (95.33853, 1.51909, 17.33462, 3.8165, 0.99911, 101.30824),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    8: (-1.0, 3.1026e-07, 4.958e-06, -2.9651e-08, -4.1064e-09, 7.6692e-11, 8.5161e-12, 0.0, 4.8019e-15),
}  # fmt: skip


def rows(d7, d16, d22, d25, d35, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (274.9299, 2.0, 1.834),  # 1
        (116.4844, 10.0, 1.49782),
        (3239.4373, 0.1, None),
        (155.704, 6.5, 1.49782),
        (561.5546, 0.1, None),  # 5
        (97.3897, 9.0, 1.49782),
        (528.3524, d7, None),
        (80.9544, 1.8, 1.840421),
        (19.9359, 9.0, None),
        (-50.9656, 1.7, 1.840421),  # 10
        (38.397, 1.9319, None),
        (37.1924, 6.0, 1.74),
        (-51.1856, 2.7, None),
        (-22.9239, 1.6, 1.840421),
        (-58.7052, 2.5, 1.804581),  # 15
        (-35.6057, d16, None),
        (INF, 1.1, None),
        (52.5071, 5.0, 1.5168),
        (-50.3699, 0.15, None),
        (32.749, 6.5, 1.5168),  # 20
        (-36.7913, 1.7, 1.834),
        (76.5301, d22, None),
        (64.1464, 3.5, 1.68893),
        (-60.2669, 1.6, 1.772789),
        (41.1154, d25, None),  # 25
        (-72.709, 1.6, 1.90265),
        (138.0658, 7.2, 1.49782),
        (-29.4373, 0.1, None),
        (635.7329, 3.6, 1.48749),
        (-113.0656, 0.15, None),  # 30
        (85.7827, 3.5, 1.48749),
        (-699.2121, 0.1, None),
        (37.0755, 8.0, 1.48749),
        (-81.4294, 2.0, 1.796681),
        (-467.4342, d35, None),  # 35
        (258821.36, 1.7, 1.840421),
        (37.9977, 3.5, 1.61293),
        (84.3733, 6.9662, None),
        (-43.8525, 1.7, 1.840421),
        (1017.9812, 6.4, 1.61293),  # 40
        (-39.6982, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956184A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
