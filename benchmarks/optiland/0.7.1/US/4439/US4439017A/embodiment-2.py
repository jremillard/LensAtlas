"""Zoom lens, 15 elements, 81.4 to 195.1 mm, f/4. Optiland 0.7.1.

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
    1: (1.6, 28.56, 12.0, 40.067185),
    2: (22.33, 18.78, 1.05, 40.074337),
    3: (36.2, 3.14, 2.82, 40.057235),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (132.88, 2.64, 1.68893),  # 1
        (65.45, 6.8, 1.497),
        (-399.13, 0.2, None),
        (85.28, 5.0, 1.497),
        (-1787.93, d5, None),  # 5
        (816.44, 2.2, 1.7725),
        (80.11, 1.5, None),
        (-567.43, 4.3, 1.84666),
        (-39.29, 2.0, 1.6968),
        (122.18, 2.58, None),  # 10
        (-50.42, 1.5, 1.6968),
        (234.59, d12, None),
        (142.09, 6.05, 1.618),
        (-32.61, 1.5, 1.7552),
        (-67.37, d15, None),  # 15
        (39.1, 4.8, 1.48749),
        (132.25, 0.15, None),
        (46.97, 3.1, 1.56873),
        (156.78, 6.13, None),
        (-638.97, 2.0, 1.834),  # 20
        (104.99, 37.56, None),
        (178.5, 2.6, 1.60342),
        (-123.05, 5.87, None),
        (-24.02, 1.5, 1.7735),
        (-111.39, 0.15, None),  # 25
        (66.12, 3.5, 1.60562),
        (-221.28, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4439017A/embodiment-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
