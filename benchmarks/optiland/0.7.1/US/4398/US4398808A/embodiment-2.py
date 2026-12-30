"""Zoom lens, 16 elements, 51.3 to 292.8 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d29
    1: (2.44, 96.38, 2.7, 100.04),
    2: (44.94, 43.4, 13.17, 100.04),
    3: (87.44, 1.14, 12.93, 100.04),
}


def rows(d5, d12, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (496.402, 4.0, 1.834),  # 1
        (114.938, 13.23, 1.497),
        (-302.726, 0.2, None),
        (108.573, 8.76, 1.56873),
        (-7840.922, d5, None),  # 5
        (1304.506, 2.2, 1.7725),
        (59.272, 4.42, None),
        (-260.092, 2.0, 1.713),
        (47.5, 5.5, 1.80518),
        (800.305, 2.91, None),  # 10
        (-65.811, 2.0, 1.6968),
        (-155.709, d12, None),
        (115.0, 3.53, 1.56873),
        (-125.0, 0.15, None),
        (87.07, 1.7, 1.80518),  # 15
        (40.377, 5.34, 1.48749),
        (-839.975, 0.15, None),
        (75.463, 3.33, 1.56873),
        (-417.685, d19, None),
        (INF, 4.2, None),  # 20
        (-49.421, 1.5, 1.60311),
        (153.254, 0.2, None),
        (21.647, 2.8, 1.7552),
        (38.616, 1.22, None),
        (92.102, 1.4, 1.6968),  # 25
        (22.53, 9.05, None),
        (-539.261, 1.5, 1.6727),
        (38.242, 5.02, 1.58913),
        (-34.376, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4398808A/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
