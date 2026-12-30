"""Zoom lens for the illumination of a wafer stepper, 3x, 190 to 570 mm, 248 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d3, d5, d13
    1: (77.96687, 15.0, 40.0, 142.49166),
    2: (24.25432, 105.08205, 42.40557, 103.70659),
    3: (10.0, 145.98277, 51.65276, 67.81301),
    4: (10.0, 172.83221, 81.87262, 10.74371),
}


def rows(d1, d3, d5, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (171.43815, 18.0, 1.50839),
        (-1132.08474, d3, None),
        (171.92962, 10.0, 1.50839),
        (64.53113, d5, None),  # 5
        (-60.25508, 13.0, 1.50839),
        (723.78037, 8.551388, None),
        (-675.45783, 30.0, 1.50839),
        (-110.0, 1.0, None),
        (1541.19265, 40.0, 1.50839),  # 10
        (-130.0, 1.0, None),
        (288.43523, 30.0, 1.50839),
        (-274.48506, d13, None),
        (-1242.27153, 13.0, 1.50839),
        (173.46912, 60.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6563567B1/table-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
