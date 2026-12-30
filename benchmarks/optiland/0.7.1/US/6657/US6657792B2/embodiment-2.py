"""Zoom lens, 8 elements, 39.28 to 195 mm, f/5.8 to 13.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d10, d14
    1: (2.5, 4.0, 14.31, 9.429235),
    2: (11.56, 4.0, 5.25, 39.91394),
    3: (11.71, 0.5, 8.6, 31.50126),
    4: (17.46, 0.5, 2.85, 84.52823),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 6.4024e-05, -2.6444e-07, 0.0),
    11: (0.0, 4.424e-05, -6.3486e-07, 1.1841e-08),
    12: (0.0, -5.9001e-05, -3.062e-07, 0.0),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-24.738, 1.5, 1.84666),  # 1
        (-41.865, 0.1, None),
        (42.018, 3.0, 1.618),
        (-51.984, d4, None),
        (-30.566, 1.0, 1.883),  # 5
        (11.699, 2.8, 1.84666),
        (76.261, d7, None),
        (13.347, 1.2, 1.84666),
        (8.79, 5.92, 1.58636),
        (-24.896, d10, None),  # 10
        (42.658, 2.9, 1.58547),
        (-218.83, 5.05, None),
        (-9.753, 1.5, 1.72916),
        (-508.814, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6657792B2/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
