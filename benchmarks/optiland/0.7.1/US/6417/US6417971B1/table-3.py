"""Zoom projection lens for a digital chip, 100 to 200 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d22, d24
    1: (9919.6, 148.33, 1.856, 280.004),
    2: (11963.0, 68.874, 63.419, 279.998),
    3: (13338.0, 29.152, 125.088, 279.986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.0424e-06, -8.1984e-10, 1.4501e-13, 5.7852e-18, -2.4707e-21, -9.0217e-26),
    3: (0.0, 3.4492e-06, -1.7946e-10, -3.3006e-13, 2.9306e-16, -7.8431e-20, 1.8517e-23),
    8: (0.0, -4.78e-07, 1.0095e-10, 7.9308e-14, 4.261e-17, -3.4798e-21, -7.6237e-24),
    9: (0.0, -9.8746e-07, 7.2987e-11, 4.3678e-14, 1.2424e-17, 3.7489e-24, -6.9653e-24),
    15: (0.0, -7.6932e-07, -1.4655e-10, -5.4268e-14, 7.2357e-18, 5.3795e-21, -5.3761e-26),
    16: (0.0, 4.4139e-07, -4.9168e-11, 9.3095e-15, 1.1944e-18, -5.2487e-21, 3.9426e-24),
    23: (0.0, 7.6092e-08, 2.5927e-11, 4.1204e-15, 1.826e-18, 2.8035e-21, 1.598e-25),
    24: (0.0, 1.3565e-07, 2.0958e-11, 1.149e-14, -7.6191e-18, 7.3884e-21, -8.4099e-25),
}  # fmt: skip


def rows(d9, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (-2758.9689, 10.0, 1.49176),
        (162.7148, 32.41289, None),
        (1317.9611, 6.0, 1.713),
        (71.7345, 5.58533, None),  # 5
        (106.5479, 10.5, 1.80518),
        (285.6476, 0.2, None),
        (140.6917, 10.5, 1.49176),
        (226.6795, d9, None),
        (INF, 10.0, None),  # 10
        (-115.7482, 4.0, 1.713),
        (372.6067, 0.2, None),
        (115.6547, 14.0, 1.64769),
        (-160.1106, 1.0, None),
        (-353.2545, 6.0, 1.49176),  # 15
        (-206.8843, 5.6817, None),
        (-257.806, 11.0, 1.5168),
        (-80.6332, 0.5, None),
        (-96.1449, 5.0, 1.80518),
        (795.2449, 6.88605, None),  # 20
        (-6516.3498, 22.0, 1.5168),
        (-67.0669, d22, None),
        (-90.0, 6.0, 1.49176),
        (-86.0735, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417971B1/table-3")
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
