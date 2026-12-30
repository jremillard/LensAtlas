"""Camera lens, 10 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.5466, 0.185, 1.72),  # 1
    (7.1111, 0.0039, None),
    (2.0412, 0.0976, 1.6388),
    (0.5863, 0.2844, None),
    (1.9356, 0.06, 1.60311),  # 5
    (0.8368, 0.1088, None),
    (9.3429, 0.2311, 1.68893),
    (-7.6425, 0.005, None),
    (1.1508, 0.0633, 1.7495),
    (0.5752, 0.1137, None),  # 10
    (0.8428, 0.3904, 1.66998),
    (-2.4971, 0.1465, None),
    (7.0175, 0.1692, 1.62004),
    (-1.0407, 0.0678, 1.80518),
    (1.6, 0.0569, None),  # 15
    (-6.0765, 0.1397, 1.62135),
    (-0.7255, 0.0039, None),
    (-6.1929, 0.0884, 1.6388),
    (-1.4001, 1.75, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3981563A/table-15")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
