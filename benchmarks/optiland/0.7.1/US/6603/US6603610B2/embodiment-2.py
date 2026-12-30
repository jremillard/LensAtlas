"""Camera lens, 9 elements, 31.9 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d17
    1: (INF, 4.96, 36.87),
    2: (1576.4, 4.87, 37.52),
    3: (195.51, 3.74, 41.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 2.012e-05, 2.416e-08, 9.119e-12),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (95.7, 4.68, 1.72916),  # 1
        (-5402.519, 0.53, None),
        (195.22, 1.67, 1.76182),
        (33.385, 3.13, None),
        (93.0, 1.3, 1.618),  # 5
        (23.44, 12.29, None),
        (38.68, 5.0, 1.801),
        (-126.23, d8, None),
        (-44.1, 1.9, 1.51742),
        (18.0, 9.39, 1.804),  # 10
        (-76.639, 1.2, None),
        (INF, 7.08, None),
        (-20.325, 1.6, 1.84666),
        (36.65, 4.74, 1.7275),
        (-48.377, 0.1, None),  # 15
        (1644.629, 4.42, 1.7725),
        (-25.2, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6603610B2/embodiment-2")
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
