"""Zoom lens, 11 elements, 32.5 to 43.982 mm, f/3 to 2.94. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d9, d12, d17, d25
    1: (4.0, 0.7, 13.0, 6.0, 9.7, 0.591),
    2: (6.825, 3.056, 7.819, 11.2, 4.5, 0.591),
    3: (9.852, 4.139, 3.709, 15.2, 0.5, 0.591),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 4.0641e-06, 3.0482e-10, 6.8891e-12),
}  # fmt: skip


def rows(d4, d7, d9, d12, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (54.423, 3.5, 1.5251),  # 1
        (26.005, 12.7, None),
        (-38.275, 1.6, 1.5168),
        (89.42, d4, None),
        (321.559, 6.3, 1.7725),  # 5
        (-27.94, 1.6, 1.7552),
        (-47.029, d7, None),
        (37.124, 4.6, 1.7725),
        (519.3, d9, None),
        (INF, 7.5, None),  # 10
        (-46.283, 1.5, 1.48749),
        (38.554, d12, None),
        (648.408, 4.5, 1.618),
        (-52.643, 1.6, 1.80518),
        (85.586, 3.0, None),  # 15
        (-1862.891, 7.0, 1.4931),
        (-34.588, d17, None),
        (127.941, 4.8, 1.48749),
        (-96.723, 0.3, None),
        (51.305, 5.7, 1.58913),  # 20
        (-456.84, 11.0, None),
        (INF, 25.0, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.50847),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785055B2/example-6")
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
