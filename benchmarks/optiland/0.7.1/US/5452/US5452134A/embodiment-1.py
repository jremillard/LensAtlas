"""Zoom lens, 6 elements, 36 to 77.6 mm, f/4.1 to 5.75. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12
    1: (29.48627, 46.70701),
    2: (14.60627, 56.612212),
    3: (0.99743, 76.13932),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.4921e-06, 8.2749e-09, -8.9468e-11, 5.263e-14),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (83.4313, 1.6, 1.772789),  # 1
        (19.5231, 7.7416, None),
        (23.7656, 2.5, 1.860741),
        (30.8899, d4, None),
        (26.801, 3.25, 1.58913),  # 5
        (-99.3871, 1.5, None),
        (19.509, 5.2, 1.5168),
        (130.8677, 0.75, None),
        (-54.611, 3.4, 1.7552),
        (18.2643, 2.1, None),  # 10
        (-282.8297, 2.45, 1.68893),
        (-26.2961, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5452134A/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
