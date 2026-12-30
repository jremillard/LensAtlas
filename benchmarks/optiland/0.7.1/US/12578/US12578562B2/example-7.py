"""Camera lens, 14 elements, 19.4 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.87  # no value depends on it

POSITIONS = {  # object distance, d7, d9, d22, d24, d26
    1: (INF, 2.58845, 6.71651, 4.79891, 8.88903, 16.779),
    2: (81.6108, 7.34608, 2.0, 3.06288, 10.60081, 17.007171),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, 5.46124e-06, 3.96542e-09, -5.72094e-11, 1.49065e-13),
    24: (-1.0, 1.34226e-05, -4.35028e-08, -3.12005e-12, 3.60919e-13),
    26: (-1.0, 2.6994e-05, 5.44918e-08, 3.79479e-10, -1.01631e-12),
}  # fmt: skip


def rows(d7, d9, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (76.2605, 2.2, 1.58144),  # 1
        (21.5, 8.863, None),
        (40.0, 1.6, 1.5168),
        (16.3297, 13.845, None),
        (226.386, 1.6, 1.49782),  # 5
        (25.1535, 4.115, 1.963),
        (37.0353, d7, None),
        (44.7152, 3.9, 1.801),
        (-507.7065, d9, None),
        (97.7677, 1.1, 1.84666),  # 10
        (23.9065, 4.0, 1.95375),
        (255.948, 5.9, None),
        (INF, 3.637, None),
        (-35.4276, 1.1, 1.7552),
        (62.9864, 0.2, None),  # 15
        (27.4558, 6.8, 1.49782),
        (-34.3996, 0.2, None),
        (29.842, 8.1, 1.49782),
        (-20.5482, 1.2, 1.95375),
        (-144.8437, 0.2, None),  # 20
        (46.4167, 4.3, 1.963),
        (-94.0236, d22, None),
        (-66.0204, 1.4, 1.861),
        (-222.4288, d24, None),
        (-21.6485, 1.4, 1.861),  # 25
        (-24.3902, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12578562B2/example-7")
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
