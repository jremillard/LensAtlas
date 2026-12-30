"""Zoom projection lens for a digital chip, 21.071 to 40.544 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d18, d23
    1: (4179.1, 53.893, 2.0, 10.5),
    2: (6171.7, 22.123, 21.249, 10.501),
    3: (2002.6, 6.488, 40.981, 10.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4196e-05, -3.1124e-08, 7.217e-12, 1.406e-13, -2.5612e-16, 1.3642e-19),
    2: (0.0, 1.1526e-05, 9.3457e-10, -2.7899e-10, 9.4564e-13, -4.6984e-16, -1.0955e-18),
    17: (0.0, -7.0619e-07, 1.5712e-11, -2.0515e-13, 2.1405e-15, 6.455e-18, -3.2905e-20),
    18: (0.0, 2.0465e-07, -5.1086e-10, 2.0254e-12, 3.0081e-15, -1.0258e-17, -6.5138e-21),
    19: (0.0, -1.2834e-06, -3.3184e-10, 3.1373e-12, 5.1744e-16, 1.4226e-17, 7.0676e-20),
    20: (0.0, -1.9866e-07, 9.8049e-10, -2.7704e-13, 2.2504e-15, 1.6525e-17, 8.5178e-20),
}  # fmt: skip


def rows(d5, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (97.9903, 4.0, 1.49176),  # 1
        (23.9903, 20.98199, None),
        (-80.1623, 3.0, 1.7725),
        (56.3974, 5.0, 1.84666),
        (-725.7978, d5, None),  # 5
        (INF, 3.02983, None),
        (68.8076, 2.0, 1.65844),
        (33.5003, 6.0, 1.58144),
        (-125.9711, 26.4973, None),
        (-27.8264, 2.0, 1.78472),  # 10
        (-1505.615, 7.0, 1.48749),
        (-40.8821, 0.5, None),
        (-528.5488, 6.0, 1.56883),
        (-55.4622, 0.2, None),
        (-528.5488, 6.0, 1.56883),  # 15
        (-55.4622, 0.5, None),
        (-120.0, 5.0, 1.49176),
        (-69.2027, d18, None),
        (INF, 4.0, 1.49176),
        (-144.0249, 1.0, None),  # 20
        (INF, 70.67, 1.5168),
        (INF, 3.0, 1.50847),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417971B1/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
