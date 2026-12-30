"""Oblique-viewing endoscope objective, 4 elements, 0.6189 mm, f/5.483. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.031  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2955, 1.88815),  # 1
    (0.9467, 0.3246, None),
    (INF, 3.3794, 1.88815),
    (INF, 0.2229, None),
    (INF, 0.0775, None),  # 5
    (2.1943, 1.2617, 1.88815),
    (-3.316, 0.1163, None),
    (2.2462, 0.681, 1.59143),
    (-1.0563, 0.2821, 1.93429),
    (-5.2068, 0.0484, None),  # 10
    (INF, 0.3876, 1.523),
    (INF, 0.4244, None),
    (INF, 0.3198, 1.51825),
    (INF, 0.0097, 1.515),
    (INF, 0.3876, 1.507),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9804381B2/example-4")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
