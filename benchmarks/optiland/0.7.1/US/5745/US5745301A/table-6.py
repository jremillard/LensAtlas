"""Small zoom lens for an electronic camera, 4-9 mm, F/2.6-2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 6
EPD = 0.2  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9
    1: (0.274, 7.981, 0.038, 3.68488),
    2: (1.305, 5.58, 0.759, 4.33332),
    3: (2.386, 3.179, 0.896, 5.51748),
    4: (3.297, 2.727, 0.104, 5.84972),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 6.1059e-05, 2.9993e-06, -1.6302e-08, -1.0399e-09, -1.7818e-11, 4.5793e-13),
    3: (0.0, 0.00024601, 9.2334e-06, -8.463e-08, -1.2976e-08, -2.9683e-10, 2.3802e-11),
    6: (-1.0, 0.0083243, -0.0020301, 0.0011581, 0.00037123, -0.00037992, 8.1376e-05),
    7: (0.0, 0.00050383, 0.00013227, -2.5209e-05, -1.8024e-05, 2.1934e-06, 5.0602e-06),
    9: (0.0, 0.0077885, 0.00044442, 0.00011285, 2.6862e-05, -3.7025e-06, -1.756e-06),
}  # fmt: skip


def rows(d2, d4, d6, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (12.7245, 3.0, 1.49354),  # 1
        (404.186, d2, None),
        (-45.1943, 2.57119, 1.59142),
        (3.5966, d4, None),
        (3.188, 3.27368, 1.48914),  # 5
        (6.8115, d6, None),
        (3.4793, 1.14834, 1.59142),
        (-4.0125, 1.52903, 1.59495),
        (10.9772, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5745301A/table-6")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
