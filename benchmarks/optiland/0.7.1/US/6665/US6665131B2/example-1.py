"""Scanner lens, 14 elements, 99.804 mm, magnification -0.8664. Optiland 0.7.1.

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
DISTANCE = 155.075  # of the object

ROWS = [  # radius, thickness, index
    (54.611, 5.4, 1.49926),  # 1
    (-349.981, 1.9, 1.518723),
    (147.015, 0.2, None),
    (64.455, 1.9, 1.529262),
    (27.256, 6.0, 1.595274),  # 5
    (104.65, 0.3, None),
    (36.883, 5.2, 1.595274),
    (143.239, 1.9, 1.516786),
    (16.6502, 5.2, 1.615215),
    (20.7999, 12.2, None),  # 10
    (INF, 11.7, None),
    (-19.3005, 5.1, 1.529262),
    (-17.0002, 2.0, 1.516786),
    (-98.205, 5.1, 1.595274),
    (-33.123, 0.3, None),  # 15
    (-121.029, 7.1, 1.595274),
    (-26.53, 1.9, 1.529262),
    (-77.998, 0.3, None),
    (-399.919, 1.9, 1.518723),
    (89.173, 7.2, 1.49926),  # 20
    (-59.701, 100.0, None),
    (INF, 0.8, 1.520327),
    (INF, 26.85928, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665131B2/example-1")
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
