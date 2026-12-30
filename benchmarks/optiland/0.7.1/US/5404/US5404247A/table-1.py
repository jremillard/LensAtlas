"""Laser scanning lens, 7 elements, 250 mm, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5145  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-98.6, 20.0, 1.61072),  # 1
    (-173.44, 0.5, None),
    (-4068.6, 15.0, 1.60732),
    (442.18, 6.0, None),
    (2384.4, 22.0, 1.61199),  # 5
    (315.7, 10.0, None),
    (-989.38, 30.0, 1.71908),
    (-233.54, 2.5, None),
    (282.21, 40.0, 1.71908),
    (-233.54, 21.69, None),  # 10
    (289.87, 40.0, 1.71908),
    (-289.87, 2.5, None),
    (-233.54, 20.0, 1.7286),
    (205.98, 50.0, None),
    (INF, 40.0, 1.52049),  # 15
    (INF, 160.9575, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5404247A/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["h_0p5deg"] = None  # this program cannot calculate it
out["h_2p5deg"] = None  # this program cannot calculate it
out["h_5p5deg"] = None  # this program cannot calculate it
out["h_8p5deg"] = None  # this program cannot calculate it
out["h_10p5deg"] = None  # this program cannot calculate it
out["h_11p5deg"] = None  # this program cannot calculate it
print(json.dumps(out))
