"""Camera lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.67273, 0.11077, 1.7859),  # 1
    (2.54888, 0.0025, None),
    (0.4678, 0.09273, 1.6935),
    (0.71105, 0.02617, None),
    (0.9654, 0.02965, 1.6727),  # 5
    (0.30026, 0.31698, None),
    (-0.32495, 0.02946, 1.80518),
    (2.45538, 0.11911, 1.8061),
    (-0.56359, 0.01209, None),
    (-1.68509, 0.08782, 1.8061),  # 10
    (-0.56275, 0.00187, None),
    (2.35652, 0.0641, 1.8061),
    (-3.15896, 0.69728, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4247171A/embodiment-5")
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
