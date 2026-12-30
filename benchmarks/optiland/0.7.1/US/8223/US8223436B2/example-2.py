"""Tele extender behind the lens, 9 elements, 2 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -49.0  # of the object

ROWS = [  # radius, thickness, index
    (136.414, 1.2, 1.83481),  # 1
    (22.175, 7.36, 1.59551),
    (-68.331, 9.43, None),
    (-58.764, 1.2, 1.7725),
    (18.051, 11.19, 1.62588),  # 5
    (-20.915, 1.2, 1.7725),
    (71.344, 0.58, None),
    (51.044, 7.75, 1.7495),
    (-27.171, 1.2, 1.8081),
    (90.127, 1.42, None),  # 10
    (150.04, 8.06, 1.65412),
    (-27.823, 0.15, None),
    (-71.798, 1.5, 1.7725),
    (1016.662, 52.75, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223436B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
