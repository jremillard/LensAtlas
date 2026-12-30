"""Zoom lens, 13 elements, 100 to 204.96 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d20, d23, d25
    1: (100.5197, 9.5655, 6.3468, 126.4774),
    2: (32.3461, 17.4659, 66.2525, 126.4911),
    3: (7.37, 23.4702, 111.7809, 126.5071),
}


def rows(d9, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (311.49, 8.05, 1.72),  # 1
        (88.65, 23.54, None),
        (-680.58, 13.3, 1.61293),
        (-159.47, 1.47, None),
        (-385.75, 6.58, 1.7725),  # 5
        (98.56, 10.75, 1.71736),
        (121.31, 20.69, None),
        (131.36, 14.01, 1.64769),
        (838.07, d9, None),
        (185.27, 10.5, 1.6935),  # 10
        (-1228.02, 5.6, None),
        (INF, 1.75, None),
        (86.16, 8.5, 1.60729),
        (214.69, 3.54, None),
        (102.55, 19.49, 1.61484),  # 15
        (235.12, 2.87, None),
        (-1196.75, 15.78, 1.84666),
        (65.5, 5.11, None),
        (-340.73, 5.97, 1.63636),
        (-98.55, d20, None),  # 20
        (371.07, 7.0, 1.62588),
        (509.08, 7.0, 1.53113),
        (3500.11, d23, None),
        (-918.24, 10.5, 1.497),
        (-260.79, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4687302A/example-4")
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
out["f_I"] = None  # this program cannot calculate it
out["f_II"] = None  # this program cannot calculate it
out["f_III"] = None  # this program cannot calculate it
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
