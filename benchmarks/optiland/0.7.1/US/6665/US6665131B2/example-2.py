"""Scanner lens, 13 elements, 97.015 mm, magnification -0.8664. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 161.8772  # of the object

ROWS = [  # radius, thickness, index
    (114.35514, 6.8, 1.49926),  # 1
    (-56.53694, 1.9, 1.518723),
    (378.20327, 0.1, None),
    (51.04294, 1.9, 1.529262),
    (25.33426, 7.4, 1.595274),  # 5
    (139.39757, 0.1, None),
    (37.22778, 5.8, 1.595274),
    (310.91251, 1.9, 1.516786),
    (17.6805, 5.1, 1.615215),
    (21.11253, 12.0, None),  # 10
    (INF, 11.0, None),
    (-20.1724, 7.1, 1.529262),
    (-129.29627, 6.1, 1.595274),
    (-35.61189, 0.1, None),
    (-180.6142, 6.4, 1.595274),  # 15
    (-31.31239, 1.9, 1.529262),
    (-49.98169, 0.1, None),
    (-238.02781, 1.9, 1.518723),
    (101.5661, 5.1, 1.49926),
    (-137.43913, 50.0, None),  # 20
    (INF, 0.8, 1.520327),
    (INF, 69.6238, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665131B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
