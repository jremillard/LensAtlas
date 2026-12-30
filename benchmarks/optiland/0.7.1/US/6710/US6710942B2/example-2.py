"""Super wide-angle lens, 20.6 mm, f/1.44, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d21, d23
    1: (INF, 4.09958, 0.80877, 38.33575),
    2: (818.5417, 2.94075, 1.42295, 38.8804),
    3: (813.6059, 3.36377, 0.99272, 38.88761),
    4: (812.2084, 3.48406, 0.87032, 38.88972),
    5: (179.3059, 0.80558, 1.63227, 40.80625),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-0.552, -2.5819e-05, -3.72434e-06, 0.0, 1.00676e-08, 0.0, -5.03834e-11, 0.0, 7.21922e-14, 0.0, -2.3465e-17, 0.0, -5.8611e-20),
    8: (-0.2835, 2.4258e-05, -2.68635e-06, 1.5255e-07, 3.55057e-09, 1.5289e-10, -6.02803e-11, 0.0, 7.66974e-14, 0.0, -2.1538e-17, 0.0, 0.0),
    19: (3.7133, 0.0, 2.18905e-05, 0.0, 2.96174e-08, 0.0, -2.48536e-11, 0.0, 4.13856e-14, 0.0, -1.404e-17, 0.0, -3.1882e-19),
}  # fmt: skip


def rows(d5, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (83.4852, 2.0, 1.804),  # 1
        (23.5, 0.2, 1.55307),
        (18.5981, 15.0, None),
        (61.9915, 5.0, 1.84666),
        (647.4681, d5, None),  # 5
        (82.0077, 1.7, 1.7725),
        (24.6563, 0.05, 1.55307),
        (23.4135, 4.8, None),
        (37.0352, 8.0, 1.48749),
        (-39.0615, 1.5, 1.6516),  # 10
        (241.0005, 0.1, None),
        (32.1851, 7.4, 1.8061),
        (-98.2972, 0.1, None),
        (56.0008, 2.0, 1.48749),
        (36.1865, 5.5, None),  # 15
        (INF, 7.0, None),
        (-21.3184, 1.5, 1.84666),
        (37.287, 6.0, 1.740144),
        (-47.2671, 0.1, None),
        (786.4409, 4.5, 1.7725),  # 20
        (-40.9659, d21, None),
        (-87.3711, 5.0, 1.796681),
        (-29.1892, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710942B2/example-2")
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
