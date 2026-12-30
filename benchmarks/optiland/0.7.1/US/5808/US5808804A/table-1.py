"""Wide projection television lens, 67.2-67.4 mm, F/1.11, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (782.946, 27.799, 0.0),
    2: (833.92, 27.585, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.9789e-06, -2.4325e-10, -3.0877e-13, 2.9847e-16, -4.753e-20, 3.1078e-23),
    2: (0.0, -1.0164e-06, 2.6434e-09, -3.04e-13, 3.9136e-16, -1.0798e-18, 4.2216e-22),
    3: (0.0, 2.3741e-06, 9.2964e-10, -4.6692e-13, -7.1667e-16, -5.3326e-19, 3.1392e-22),
    4: (0.0, 1.5056e-06, -3.4513e-09, 1.0655e-12, -2.842e-16, -1.9546e-19, 2.1177e-22),
    7: (0.0, -4.3229e-06, 4.3275e-09, -5.0739e-12, 4.1364e-16, 5.2528e-19, 6.4294e-22),
    8: (0.0, -4.0759e-06, 5.238e-10, -1.5152e-12, -1.7269e-15, 1.1311e-18, 7.7614e-22),
    9: (0.0, -1.5854e-07, 4.3268e-11, 8.2367e-12, -1.5075e-14, 1.209e-17, -3.5135e-21),
    10: (0.0, 1.2892e-06, 2.0668e-09, -2.2493e-12, 8.5919e-15, -7.9322e-18, 2.2602e-21),
    11: (0.0, -7.9466e-06, 1.8644e-08, -3.6845e-11, 4.1109e-14, -2.3688e-17, 5.1803e-21),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (74.1674, 8.0, 1.59495),  # 1
        (287.9539, 4.33253, None),
        (-251.5806, 6.0, 1.49354),
        (92.5487, 0.5, None),
        (97.4261, 18.82008, 1.64129),  # 5
        (-97.4261, 0.5, None),
        (70.9771, 7.0, 1.49354),
        (80.1772, 6.41882, None),
        (619.8514, 10.0, 1.49354),
        (-76.5444, d10, None),  # 10
        (-41.643, 4.0, 1.49354),
        (-41.3, 7.0, 1.433),
        (INF, 14.6, 1.566),
        (-350.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808804A/table-1")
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
print(json.dumps(out))
