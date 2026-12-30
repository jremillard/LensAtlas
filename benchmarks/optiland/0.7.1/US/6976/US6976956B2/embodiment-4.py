"""Stereo endoscope with relay lenses, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.27  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.3, None),
    (2.666, 1.0, 1.883),
    (0.6568, 0.465, None),
    (INF, 0.4, 1.883),  # 5
    (INF, 2.938, 1.883),
    (-2.9259, 0.3, None),
    (-10.3818, 0.4, 1.62004),
    (15.1216, 0.562, 1.788),
    (-4.9186, 0.3, None),  # 10
    (6.1372, 1.797, 1.618),
    (-1.8144, 1.075, 1.84666),
    (-2.686, 0.3, None),
    (-2.2723, 0.615, 1.78472),
    (-14.0716, 0.437, 1.6968),  # 15
    (-4.9749, 7.5, None),
    (18.432, 37.23, 1.51633),
    (-8.3411, 6.671, 1.85026),
    (-24.0584, 0.3, None),
    (36.1875, 1.0, 1.8061),  # 20
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-36.1875, 0.3, None),
    (24.0584, 6.671, 1.85026),
    (8.3411, 37.23, 1.51633),  # 25
    (-18.432, 10.0, None),
    (18.432, 37.23, 1.51633),
    (-8.3411, 6.671, 1.85026),
    (-24.0584, 0.3, None),
    (36.1875, 1.0, 1.8061),  # 30
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-36.1875, 0.3, None),
    (24.0584, 6.671, 1.85026),
    (8.3411, 37.23, 1.51633),  # 35
    (-18.432, 10.0, None),
    (18.432, 37.23, 1.51633),
    (-8.3411, 6.671, 1.85026),
    (-24.0584, 0.3, None),
    (36.1875, 1.0, 1.8061),  # 40
    (INF, 10.0, 1.51633),
    (INF, 1.0, 1.8061),
    (-36.1875, 0.3, None),
    (24.0584, 6.671, 1.85026),
    (8.3411, 37.23, 1.51633),  # 45
    (-18.432, 5.0, None),
    (INF, 6.0, None),
    (INF, 9.0, None),
    (-15.7631, 4.949, 1.816),
    (-8.9021, 2.525, None),  # 50
    (9.9691, 4.48, 1.72916),
    (-16.7003, 2.578, 1.7552),
    (4.2972, 3.722, None),
    (52.6411, 1.0, 1.5927),
    (117.6536, 7.067, 1.618),  # 55
    (-77.995, 1.037, None),
    (8.7799, 7.0, 1.72916),
    (13.9542, 49.995, None),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-4")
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
