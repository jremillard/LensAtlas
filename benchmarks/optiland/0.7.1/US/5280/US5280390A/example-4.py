"""Zoom lens, 9 elements, 25.87 to 48.7 mm, f/3.9 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (8.786, 8.837742),
    2: (1.97, 37.085507),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.2349485e-05, 7.1985252e-08, -3.1742409e-09),
    11: (0.0, 8.5463783e-05, 1.2715046e-06, -1.7976101e-08),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (161.33, 1.4, 1.834),  # 1
        (11.508, 3.62, None),
        (-104.61, 1.947, 1.49176),
        (-100.813, 0.15, None),
        (14.399, 3.16, 1.71736),  # 5
        (98.949, 5.048, None),
        (20.087, 3.771, 1.48749),
        (-9.398, 1.37, 1.84666),
        (-15.717, 2.092, None),
        (-25.783, 1.4, 1.49176),  # 10
        (-17.398, d11, None),
        (-19.188, 2.536, 1.80518),
        (-13.125, 2.85, None),
        (-11.99, 1.35, 1.834),
        (-18.46, 1.784, None),  # 15
        (-12.579, 1.4, 1.834),
        (-41.56, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5280390A/example-4")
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
print(json.dumps(out))
