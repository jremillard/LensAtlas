"""Camera lens, 8 elements, 40 mm, f/3.24. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d4, d12
    1: (INF, 11.9639, 1.2),
    2: (88.55, 11.6564, 17.1344),
    3: (48.709, 11.4549, 33.1268),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.4363, -1.4167e-05, -7.2437e-08, -2.7986e-10, -1.5967e-12),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-63.9517, 0.9, 1.52249),  # 1
        (17.5347, 3.31, None),
        (160.2107, 2.73, 1.744),
        (-42.212, d4, None),
        (35.407, 5.0, 1.744),  # 5
        (-39.1498, 4.18, None),
        (-210.2646, 2.25, 1.48749),
        (-20.8349, 0.9, 1.74077),
        (26.6445, 3.6, None),
        (INF, 1.65, None),  # 10
        (438.8641, 3.71, 1.744),
        (-26.0822, d12, None),
        (-107.1341, 0.9, 1.51823),
        (38.3363, 0.74, None),
        (108.9497, 2.86, 1.744),  # 15
        (-83.7148, 39.57884, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8395849B2/table-4")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
