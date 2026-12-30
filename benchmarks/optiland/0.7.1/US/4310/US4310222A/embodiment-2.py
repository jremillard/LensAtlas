"""Retrofocus wide-angle lens, 14 elements, 14.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.556e-06, 2.591e-09, -1.015e-11, 2.128e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (38.794, 3.1, 1.72),  # 1
    (24.997, 12.41, None),
    (58.28, 5.02, 1.6031),
    (46.009, 0.15, None),
    (33.022, 1.7, 1.6968),  # 5
    (17.647, 5.39, None),
    (32.787, 1.3, 1.7725),
    (17.218, 6.32, None),
    (266.96, 1.5, 1.6968),
    (13.984, 12.08, 1.60342),  # 10
    (-43.016, 2.2, None),
    (INF, 1.8, 1.51633),
    (INF, 0.8, None),
    (74.564, 7.84, 1.51118),
    (-14.201, 0.94, None),  # 15
    (-12.614, 0.9, 1.7725),
    (-26.958, 1.7, None),
    (129.909, 2.0, 1.64769),
    (12.278, 6.9, 1.69895),
    (50.377, 0.83, None),  # 20
    (-80.749, 0.8, 1.84666),
    (28.151, 4.4, 1.48749),
    (-15.466, 0.15, None),
    (493.467, 2.85, 1.7725),
    (-33.952, 36.3, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310222A/embodiment-2")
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
