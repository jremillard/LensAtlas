"""Camera lens, 15 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.600183, 0.4042, 1.51633),  # 1
    (35.792879, 0.0085, None),
    (2.403558, 0.1024, 1.85026),
    (1.239689, 0.3099, None),
    (3.025693, 0.0808, 1.84666),  # 5
    (1.273261, 0.3711, None),
    (-4.445421, 0.0808, 1.62041),
    (2.332049, 0.1228, None),
    (4.107706, 1.7626, 1.68893),
    (-3.702201, 0.1561, None),  # 10
    (2.19415, 0.0737, 1.48749),
    (3.552393, 0.1561, None),
    (4.578686, 0.6465, 1.51633),
    (2147.483648, 0.1888, None),
    (INF, 0.2694, None),  # 15
    (-1.391491, 0.0885, 1.804),
    (2.044073, 0.3734, 1.62004),
    (-1.630268, 0.0108, None),
    (2.215166, 0.322, 1.497),
    (-2.265067, 0.3568, None),  # 20
    (1.399844, 0.3988, 1.497),
    (-2.071879, 0.0566, 1.834),
    (-12.803637, 0.1183, None),
    (2.237745, 0.0637, 1.80518),
    (0.975693, 0.0931, None),  # 25
    (1.642177, 0.5306, 1.58913),
    (-1.07296, 0.0636, 1.8044),
    (133.449185, 0.2694, None),
    (INF, 0.1239, 1.51633),
    (INF, 0.9819, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9164261B2/example-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
