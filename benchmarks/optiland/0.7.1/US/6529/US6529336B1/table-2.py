"""Projection television lens with a diffractive surface, F/1.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (669.93, 27.96),
    2: (767.93, 27.243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.362e-06, -3.0451e-11, -1.6856e-12, -9.8743e-17, 6.9042e-19, -2.0047e-22),
    2: (0.0, -4.0532e-07, 5.7926e-10, -1.6747e-12, -7.2393e-16, 1.2554e-18, -2.879e-22),
    9: (0.0, 1.4074e-06, -6.4383e-10, 8.5939e-12, -8.576e-15, 5.1244e-18, -1.6711e-21),
    10: (0.0, 2.1954e-06, 4.1546e-09, -6.3741e-12, 1.7081e-14, -1.4451e-17, 4.3058e-21),
    11: (0.0, -8.8062e-06, 3.1881e-08, -7.2816e-11, 8.6836e-14, -5.1853e-17, 1.1727e-20),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (48.2124, 6.0, 1.4938),  # 1
        (48.8057, 26.68512, None),
        (62.2295, 18.0, 1.59142),
        (-170.9164, 1.0, None),
        (19996000.0, 0.005, 9999.0),  # 5
        (INF, 6.0, 1.4938),
        (INF, 6.6, None),
        (INF, 3.91941, None),
        (-1279.619, 7.0, 1.4938),
        (-94.3146, d10, None),  # 10
        (-43.9745, 4.0, 1.4938),
        (-44.0, 9.0, 1.432),
        (INF, 14.1, 1.562),
        (-350.0, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6529336B1/table-2")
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
