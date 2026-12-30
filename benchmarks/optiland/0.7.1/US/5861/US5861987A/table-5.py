"""Stereo endoscope that splits the light behind the relay lenses, third embodiment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.071  # no value depends on it
DISTANCE = 10.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.51633),  # 1
    (INF, 0.1, None),
    (INF, 0.2, 1.64769),
    (0.6637, 0.3, None),
    (INF, 3.1135, 1.883),  # 5
    (-1.6884, 0.3, None),
    (-1.8348, 0.4, 1.59551),
    (3.6295, 1.0, 1.788),
    (-5.0327, 0.2, None),
    (3.4858, 1.7, 1.7725),  # 10
    (-6.4317, 0.5, None),
    (-1.7123, 0.45, 1.80518),
    (INF, 1.3, 1.51633),
    (-1.993, 1.5, None),
    (INF, 2.7, None),  # 15
    (8.3956, 9.6653, 1.7725),
    (-2.251, 1.0, 1.834),
    (-11.2786, 3.1347, None),
    (16.651, 3.0, 1.7725),
    (-16.651, 3.1347, None),  # 20
    (11.2786, 1.0, 1.834),
    (2.251, 9.6653, 1.7725),
    (-8.3956, 2.7, None),
    (INF, 2.7, None),
    (8.3956, 9.6653, 1.7725),  # 25
    (-2.251, 1.0, 1.834),
    (-11.2786, 3.1347, None),
    (16.651, 3.0, 1.7725),
    (-16.651, 3.1347, None),
    (11.2786, 1.0, 1.834),  # 30
    (2.251, 9.6653, 1.7725),
    (-8.3956, 2.7, None),
    (INF, 2.7, None),
    (8.3956, 9.6653, 1.7725),
    (-2.251, 1.0, 1.834),  # 35
    (-11.2786, 3.1347, None),
    (16.651, 3.0, 1.7725),
    (-16.651, 3.1347, None),
    (11.2786, 1.0, 1.834),
    (2.251, 9.6653, 1.7725),  # 40
    (-8.3956, 2.7, None),
    (INF, 2.7, None),
    (8.3956, 9.6653, 1.7725),
    (-2.251, 1.0, 1.834),
    (-11.2786, 3.1347, None),  # 45
    (16.651, 3.0, 1.7725),
    (-16.651, 3.1347, None),
    (11.2786, 1.0, 1.834),
    (2.251, 9.6653, 1.7725),
    (-8.3956, 2.7, None),  # 50
    (INF, 2.7, None),
    (8.3956, 9.6653, 1.7725),
    (-2.251, 1.0, 1.834),
    (-11.2786, 3.1347, None),
    (16.651, 3.0, 1.7725),  # 55
    (-16.651, 3.1347, None),
    (11.2786, 1.0, 1.834),
    (2.251, 9.6653, 1.7725),
    (-8.3956, 2.7, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861987A/table-5")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
