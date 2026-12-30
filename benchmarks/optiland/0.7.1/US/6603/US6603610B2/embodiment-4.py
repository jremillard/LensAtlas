"""Camera lens, 9 elements, 30.9 mm, f/1.85. Optiland 0.7.1.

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
    1: (INF, 8.96, 36.9),
    2: (1528.2, 8.65, 37.53),
    3: (199.85, 6.65, 41.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 2.266e-05, 3.59e-08, -6e-11),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (149.592, 3.8, 1.7725),  # 1
        (-600.737, 0.1, None),
        (204.372, 1.67, 1.62713),
        (21.638, 5.33, None),
        (81.276, 1.5, 1.618),  # 5
        (31.87, 9.15, None),
        (36.155, 4.16, 1.834),
        (-205.958, d8, None),
        (-38.076, 1.5, 1.52),
        (18.0, 9.19, 1.81),  # 10
        (-55.227, 0.7, None),
        (INF, 4.92, None),
        (-22.345, 1.5, 1.81874),
        (41.606, 4.09, 1.7275),
        (-61.973, 0.1, None),  # 15
        (-3505.674, 4.42, 1.72916),
        (-25.02, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6603610B2/embodiment-4")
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
