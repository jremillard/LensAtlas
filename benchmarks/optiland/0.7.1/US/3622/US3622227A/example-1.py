"""US3622227A/example-1: camera lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 2.8

ROWS = [  # radius, thickness, index
    (2.5, 0.1125, 1.62041),  # 1
    (0.8958, 0.2625, None),
    (3.75, 0.2292, 1.62041),
    (-3.75, 0.0042, None),
    (1.25, 0.1125, 1.62041),  # 5
    (0.4583, 0.4083, None),
    (1.0521, 0.1667, 1.62004),
    (-0.7742, 0.125, 1.51823),
    (-1.4542, 0.04167, None),
    (INF, 0.06253, None),  # 10: stop
    (-3.5417, 0.2208, 1.7847),
    (1.35, 0.0979, None),
    (-5, 0.0417, 1.7847),
    (1.1729, 0.225, 1.62041),
    (-0.8333, 0.0042, None),  # 15
    (8, 0.1458, 1.744),
    (-1.9423, 1.5597, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3622227A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
