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
    (2.5521, 0.185, 1.72),  # 1
    (6.8978, 0.0039, None),
    (2.045, 0.0976, 1.6388),
    (0.583, 0.2844, None),
    (1.8932, 0.06, 1.60311),  # 5
    (0.8414, 0.1088, None),
    (69.3067, 0.2318, 1.68893),
    (-5.9101, 0.005, None),
    (1.1174, 0.0633, 1.7495),
    (0.5685, 0.1137, None),  # 10
    (0.8083, 0.3906, 1.66998),
    (-2.404, 0.1465, None),
    (5.9476, 0.1692, 1.62004),
    (-0.6384, 0.0678, 1.80518),
    (1.6605, 0.0569, None),  # 15
    (-6.4209, 0.1396, 1.62135),
    (-0.6749, 0.0039, None),
    (-5.0481, 0.1027, 1.6388),
    (-1.4297, 1.76, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3981563A/table-19")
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
