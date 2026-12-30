"""Zoom lens, 7 elements, 39.316 to 82.383 mm, f/4.65 to 6.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.8086, 6.993189),
    2: (6.4481, 25.428376),
    3: (1.85, 49.559803),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (19.7115, 2.1421, 1.744),  # 1
        (50.0884, 1.7709, None),
        (-26.0969, 2.5334, 1.8044),
        (19.4547, 0.7502, None),
        (23.8846, 8.099, 1.58913),  # 5
        (-25.5622, 0.1696, None),
        (62.0996, 3.0273, 1.56873),
        (-31.3146, 0.9702, None),
        (INF, d9, None),
        (891.7207, 2.792, 1.53172),  # 10
        (-21.996, 0.1947, None),
        (-36.4061, 1.3714, 1.72916),
        (101.9587, 6.9837, None),
        (-14.0846, 2.0, 1.72916),
        (-37.4899, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-1")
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
