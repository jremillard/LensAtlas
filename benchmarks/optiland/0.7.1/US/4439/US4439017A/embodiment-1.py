"""Zoom lens, 15 elements, 81.4 to 194.2 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d15, d27
    1: (1.65, 29.52, 12.0, 40.39547),
    2: (22.38, 19.62, 1.17, 40.39048),
    3: (37.65, 2.23, 3.29, 40.40497),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (111.84, 2.8, 1.72825),  # 1
        (62.77, 7.21, 1.497),
        (-758.0, 0.16, None),
        (96.72, 5.3, 1.49831),
        (-877.93, d5, None),  # 5
        (-2966.17, 1.59, 1.713),
        (74.0, 2.12, None),
        (-398.95, 4.56, 1.80518),
        (-36.16, 1.59, 1.6968),
        (200.51, 2.55, None),  # 10
        (-54.81, 1.59, 1.6968),
        (348.75, d12, None),
        (168.68, 6.36, 1.618),
        (-33.68, 1.5, 1.7552),
        (-67.15, d15, None),  # 15
        (36.91, 3.61, 1.497),
        (109.76, 2.95, None),
        (46.8, 4.93, 1.56873),
        (120.01, 3.22, None),
        (-519.351, 1.5, 1.834),  # 20
        (145.18, 38.33, None),
        (86.55, 2.3, 1.60342),
        (-851.34, 3.57, None),
        (-23.19, 1.5, 1.7725),
        (-178.28, 0.15, None),  # 25
        (70.73, 4.5, 1.60562),
        (-95.86, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4439017A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[15:27]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
