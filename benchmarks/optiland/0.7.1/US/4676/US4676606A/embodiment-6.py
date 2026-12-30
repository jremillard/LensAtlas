"""Relay lens for a rigid endoscope, natural size. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 6.629  # of the object

ROWS = [  # radius, thickness, index
    (279.608, 5.017, 1.6968),  # 1
    (-31.85, 1.108, None),
    (8.248, 5.954, 1.6968),
    (-42.739, 1.654, 1.5927),
    (4.042, 6.982, None),  # 5
    (-4.001, 1.786, 1.78472),
    (67.283, 6.3513, 1.6968),
    (-8.302, 3.407, None),
    (-308.943, 4.477, 1.788),
    (-25.8713, 6.643, None),  # 10
    (25.8713, 4.477, 1.788),
    (308.943, 3.407, None),
    (8.302, 6.3513, 1.6968),
    (-67.283, 1.786, 1.78472),
    (4.001, 6.982, None),  # 15
    (-4.042, 1.654, 1.5927),
    (42.739, 5.954, 1.6968),
    (-8.248, 1.108, None),
    (31.85, 5.017, 1.6968),
    (-279.608, 6.629, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4676606A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f_half"] = focal_length(build(ROWS[10:20]))
print(json.dumps(out))
