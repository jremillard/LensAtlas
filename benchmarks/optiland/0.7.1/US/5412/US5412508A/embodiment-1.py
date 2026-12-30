"""Zoom lens, 5 elements, 36 to 66.7 mm, f/5.5 to 7.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (13.0654, 10.20359),
    2: (6.9978, 25.95616),
    3: (3.8013, 41.22465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-29.895477, -7.9568e-05, -3.47716e-06, 1.18798e-07, -3.03034e-09),
    8: (3.36662, -8.55497e-06, -6.66297e-11, -2.41659e-09, 1.27578e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-14.6948, 2.3661, 1.754),  # 1
        (-33.6339, 0.0, None),
        (10.3686, 2.2313, 1.508),
        (14.0592, 1.8556, None),
        (34.54439, 2.6462, 1.491),  # 5
        (-15.0073, d6, None),
        (-62.423, 3.0, 1.491),
        (-23.39927, 4.6983, None),
        (-11.5845, 1.0, 1.636),
        (-267.0023, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5412508A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
