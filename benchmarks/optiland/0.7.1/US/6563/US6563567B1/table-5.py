"""Zoom lens for the illumination of a wafer stepper, 3x, 200 to 600 mm, 248 nm. Optiland 0.7.1.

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

POSITIONS = {  # d1, d3, d11, d13
    1: (29.834241, 176.157154, 60.419144, 9.456398),
    2: (8.531256, 121.422675, 30.985358, 114.927649),
    3: (15.409789, 70.99441, 60.209359, 129.25338),
    4: (8.531256, 10.0, 162.07317, 95.26251),
}


def rows(d1, d3, d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-185.0645, 13.0, 1.50839),
        (3586.41632, d3, None),
        (384.28464, 27.438625, 1.50839),
        (-271.20132, 1.0, None),  # 5
        (97.04956, 39.694311, 1.50839),
        (-2482.11415, 1.0, None),
        (93.60504, 21.938153, 1.50839),
        (144.9271, 17.078265, None),
        (-219.42806, 8.0, 1.50839),  # 10
        (52.67801, d11, None),
        (-100.31175, 13.0, 1.50839),
        (-199.93788, d13, None),
        (713.30899, 21.983709, 1.50839),
        (-168.61553, 60.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6563567B1/table-5")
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
