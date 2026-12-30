"""Camera lens, 10 elements, 1 mm, f/1.251. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    12: (-1.0, -1.1482231),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.2, 0.08, 1.6204),  # 1
    (2.9, 0.03, None),
    (3.1, 0.07, 1.618),
    (1.05, 0.59237, None),
    (1.50065, 0.132283, 1.7882),  # 5
    (6.00029, 0.035, None),
    (6.00029, 0.132283, 1.7882),
    (-4.18398, 0.002756, None),
    (0.98494, 0.239798, 1.7882),
    (-14.218, 0.210863, 1.7173),  # 10
    (0.85915, 0.204804, None),
    (-51.9475, 0.052372, 1.5481),
    (0.90361, 0.162631, None),
    (-0.82289, 0.041346, 1.7618),
    (0.95715, 0.20668, 1.7882),  # 15
    (-0.8168, 0.002756, None),
    (1.46297, 0.121, 1.7882),
    (-2.14303, 0.71796, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4089591A/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
