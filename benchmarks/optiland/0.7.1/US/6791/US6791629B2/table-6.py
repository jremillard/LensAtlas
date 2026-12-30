"""US6791629B2: projection television lens, 76.832 mm, F/1.24, table 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (764.72, 25.453, -0.00016624),
    2: (825.16, 25.069, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.6427e-06, -2.432e-09, -1.5053e-12, 2.3008e-15, -8.4731e-19, 9.1176e-23),
    2: (0.0, -7.1469e-07, -3.1506e-09, 7.9027e-14, 1.1139e-15, -2.6303e-19, -2.8511e-23),
    9: (0.0, -2.3508e-06, 1.4105e-09, -6.3228e-12, 4.153e-15, -2.07e-19, -1.431e-21),
    10: (0.0, -7.8771e-07, -1.4709e-09, 1.1503e-12, -4.893e-15, 5.6562e-18, -2.6873e-21),
    11: (0.0, -2.1861e-06, 1.1653e-08, -2.6999e-11, 3.6009e-14, -2.4483e-17, 6.8304e-21),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (50.8103, 5.0, 1.49378),  # 1
        (52.5368, 10.16775, None),
        (INF, 7.5, None),
        (67.73, 27.0, 1.5914),
        (-67.73, 5.0, 1.62408),  # 5
        (-119.2142, -6.13, None),
        (INF, 14.43147, None),
        (INF, 8.67071, None),
        (-318.9673, 7.3, 1.49378),
        (-83.1955, d10, None),  # 10
        (-36.9497, 4.0, 1.49378),
        (-43.0, 9.0, 1.4374),
        (INF, 14.1, 1.56301),
        (-350.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791629B2/table-6")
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
