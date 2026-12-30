"""Camera lens, 10 elements, 36 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d15
    1: (INF, 2.52),
    2: (73.902, 20.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.5224e-05, -1.53805e-08, -2.09324e-10, 1.6032e-12),
}  # fmt: skip


def rows(d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-135.292, 1.0, 1.80809),  # 1
        (34.426, 6.07, None),
        (71.397, 3.91, 1.90043),
        (-50.803, 0.67, None),
        (-46.367, 1.0, 1.48749),  # 5
        (19.477, 6.2, 1.90043),
        (231.713, 4.35, None),
        (INF, 3.93, None),
        (59.885, 2.22, 1.6968),
        (-868.147, 4.02, None),  # 10
        (-52.901, 5.28, 1.76802),
        (-12.0, 0.8, 1.85478),
        (77.309, 5.41, None),
        (608.518, 6.96, 1.91082),
        (-27.871, d15, None),  # 15
        (-86.302, 2.23, 2.001),
        (-54.807, 11.58, None),
        (-30.478, 1.6, 1.85478),
        (-59.303, 11.557874, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10802246B2/data-5")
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
