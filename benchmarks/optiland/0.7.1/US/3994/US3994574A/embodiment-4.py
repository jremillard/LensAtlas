"""Camera lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.9159, 0.1224, 1.6779),  # 1
    (5.2732, 0.0041, None),
    (0.7263, 0.0408, 1.65016),
    (0.3793, 0.1714, None),
    (3.9613, 0.0408, 1.64328),  # 5
    (0.5219, 0.0973, None),
    (0.8505, 0.5308, 1.80518),
    (10.3139, 0.082, None),
    (1.9531, 0.193, 1.6935),
    (-1.0077, 0.0408, 1.80518),  # 10
    (1.7984, 0.0584, None),
    (-1.5089, 0.0898, 1.6779),
    (-0.6176, 0.0041, None),
    (-33.8252, 0.0824, 1.6779),
    (-1.1853, 1.54945, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3994574A/embodiment-4")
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
