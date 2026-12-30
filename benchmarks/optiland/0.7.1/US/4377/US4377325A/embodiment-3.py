"""Zoom lens, 10 elements, 102.71 to 193.23 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d11, d17
    1: (1.879, 39.428, 13.804, 90.241437),
    2: (22.954, 18.354, 34.878, 90.006313),
    3: (38.089, 3.218, 50.013, 90.022919),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (83.719, 7.8, 1.60311),  # 1
        (-178.01, 2.49, 1.59551),
        (213.01, d3, None),
        (127.605, 1.58, 1.47069),
        (50.027, 5.63, None),  # 5
        (-52.717, 1.49, 1.56873),
        (76.081, 6.3, 1.68893),
        (-516.424, d8, None),
        (95.301, 1.51, 1.80518),
        (44.296, 8.23, 1.62299),  # 10
        (-86.766, d11, None),
        (45.454, 4.71, 1.72),
        (105.219, 9.32, None),
        (-2263.939, 3.22, 1.66755),
        (43.134, 9.05, None),  # 15
        (95.423, 4.43, 1.62012),
        (-2903.76, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-3")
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
