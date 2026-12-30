"""Zoom lens, 9 elements, 1 to 2.833 mm, f/2.31 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d15, d19
    1: (2.91504, 0.41638, 0.370705),
    2: (1.37073, 1.26928, 0.370685),
    3: (0.41689, 2.76185, 0.370636),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (1.0, 0.0852229, -0.0209, 0.000481258),
}  # fmt: skip


def rows(d5, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.5971, 0.1805, 1.8061),  # 1
        (1.3848, 0.3888, None),
        (-7.6324, 0.1528, 1.5168),
        (1.3383, 0.4444, 1.84666),
        (3.9968, d5, None),  # 5
        (INF, 0.1389, None),
        (4.9313, 0.2777, 1.835),
        (-8.283, 0.0208, None),
        (1.4933, 0.8193, 1.67003),
        (-2.1814, 0.5277, 1.84666),  # 10
        (1.1523, 0.1875, None),
        (-8.3879, 0.2638, 1.6727),
        (-3.5878, 0.2222, None),
        (1.8812, 0.3472, 1.702),
        (26.2269, d15, None),  # 15
        (10.0165, 0.2638, 1.66547),
        (-5.4457, 0.1389, None),
        (INF, 0.5319, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124984A/embodiment-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
