"""Wide-angle zoom lens for a reflex camera, 12 elements, 18.62 to 33.89 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d8, d11, d23
    1: (15.02, 8.47, 37.02),
    2: (7.91, 5.13, 44.93),
    3: (1.4, 1.4, 58.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 1.1264e-05, 1.3342e-07, -7.5733e-10),
    6: (-1.0, -3.799e-05, 4.9293e-08, -9.7407e-10),
}  # fmt: skip


def rows(d8, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (40.623, 1.5, 1.7725),  # 1
        (14.9, 7.75, None),
        (66.393, 1.5, 1.7725),
        (18.346, 3.58, None),
        (40.464, 2.2, 1.52538),  # 5
        (26.924, 2.36, None),
        (88.278, 3.33, 1.80518),
        (-88.278, d8, None),
        (24.75, 3.81, 1.53172),
        (-24.75, 1.6, 1.834),  # 10
        (-328.301, d11, None),
        (INF, 1.7, None),
        (45.385, 2.51, 1.54814),
        (-45.385, 0.3, None),
        (38.025, 3.46, 1.51742),  # 15
        (-19.31, 1.5, 1.79952),
        (-2345.73, 8.25, None),
        (134.792, 1.5, 1.84666),
        (24.33, 1.4, None),
        (325.5, 2.98, 1.51633),  # 20
        (-27.773, 0.1, None),
        (-814.439, 2.44, 1.51742),
        (-50.165, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853497B2/embodiment-5")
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
