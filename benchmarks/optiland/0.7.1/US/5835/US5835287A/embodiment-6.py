"""Zoom lens, 4 elements, 31.875 to 48.75 mm, f/7.8 to 9.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d5, d6, d10
    1: (13.866, 1.25, 13.407, 31.107),
    2: (6.282, 8.834, 6.406, 37.919),
    3: (2.235, 12.881, 0.625, 43.513),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -9.25747e-06, -1.69397e-07, 1.84503e-09, -6.20878e-12),
    9: (0.0, -9.10285e-05, 4.0226e-07, -1.2331e-08, 8.83985e-11),
}  # fmt: skip


def rows(d3, d5, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (124.839, 1.5, 1.65844),  # 1
        (20.8333, 7.5, None),
        (INF, d3, None),
        (17.259, 2.5, 1.49108),
        (75.0479, d5, None),  # 5
        (INF, d6, None),
        (17.4813, 3.214, 1.48749),
        (-105.3704, 5.281, None),
        (-73.0714, 1.625, 1.58518),
        (41.5076, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835287A/embodiment-6")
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
