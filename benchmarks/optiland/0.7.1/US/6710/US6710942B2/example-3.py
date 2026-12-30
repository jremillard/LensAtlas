"""Super wide-angle lens, 20.6 mm, f/1.44, example 3. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d22, d24
    1: (INF, 4.06995, 0.81269, 37.25891),
    2: (824.8475, 2.0935, 2.1962, 37.85185),
    3: (817.8938, 2.80176, 1.5102, 37.8296),
    4: (816.5739, 2.93687, 1.37923, 37.82545),
    5: (350.1085, 1.07458, 2.46014, 38.60683),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-0.5685, -3.0106e-05, -4.6479e-06, 0.0, 6.8034e-09, 0.0, -5.5751e-11, 0.0, 7.7818e-14, 0.0, -2.5455e-17, 0.0, -5.8611e-20),
    8: (0.0819, 5.0177e-05, -5.3181e-08, 2.1734e-07, 5.9036e-09, 4.695e-10, -5.2206e-11, 0.0, 9.1362e-14, 0.0, -2.1538e-17, 0.0, 0.0),
    20: (4.9407, 0.0, 1.9329e-05, 0.0, 4.2357e-08, 0.0, -1.2501e-11, 0.0, -3.0992e-14, 0.0, 9.6159e-17, 0.0, 1.2212e-18),
}  # fmt: skip


def rows(d5, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (74.837, 2.0, 1.804),  # 1
        (24.7, 0.2, 1.55307),
        (18.6516, 17.3, None),
        (38.6123, 4.0, 1.84666),
        (80.5429, d5, None),  # 5
        (123.5009, 1.7, 1.7725),
        (29.0, 0.1, 1.55307),
        (28.7241, 4.65, None),
        (INF, 2.0, None),
        (52.7728, 6.0, 1.603001),  # 10
        (-35.9197, 1.0, 1.651599),
        (278.4907, 0.1, None),
        (38.5522, 7.45, 1.834),
        (-163.8707, 0.1, None),
        (81.9485, 3.0, 1.48749),  # 15
        (42.7705, 3.85, None),
        (INF, 7.0, None),
        (-34.7197, 1.5, 1.84666),
        (33.2411, 7.0, 1.748099),
        (-45.7479, 0.1, None),  # 20
        (263.2851, 3.0, 1.748099),
        (-180.0589, d22, None),
        (-160.9083, 5.7, 1.748099),
        (-28.262, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710942B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_5"] = magnification(lens)
out["image_5"] = focus(lens)
print(json.dumps(out))
