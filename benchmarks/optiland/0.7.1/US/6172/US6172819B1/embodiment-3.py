"""Zoom lens, 7 elements, 29 to 78 mm, f/4.1 to 10.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d14
    1: (7.68, 8.215658),
    2: (3.85, 25.567686),
    3: (1.96, 48.56245),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 0.00021331, 1.6587e-06, 6.6966e-08),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (17.733, 1.7, 1.54475),  # 1
        (93.173, 0.99, None),
        (-10.251, 1.0, 1.84999),
        (-87.853, 0.9, None),
        (2055.322, 2.53, 1.5),  # 5
        (-9.755, 0.1, None),
        (35.305, 2.91, 1.59773),
        (-7.262, 1.2, 1.83999),
        (-14.482, 1.0, None),
        (INF, d10, None),  # 10
        (-22.608, 1.92, 1.58547),
        (-14.399, 3.04, None),
        (-6.9, 1.5, 1.804),
        (-27.829, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6172819B1/embodiment-3")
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
