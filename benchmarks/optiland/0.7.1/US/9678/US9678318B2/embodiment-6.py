"""Zoom lens, 23 elements, 8 to 120 mm, f/1.8 to 2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.4  # no value depends on it

POSITIONS = {  # d11, d20, d23
    1: (0.7, 40.32, 4.88),
    2: (29.97, 8.35, 7.59),
    3: (42.44, 2.77, 0.7),
}


def rows(d11, d20, d23):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (-327.39176, 2.2, 1.800999),  # 1
        (212.30166, 6.16736, None),
        (13317.8326, 2.2, 1.84666),
        (112.75087, 10.43625, 1.43875),
        (-190.12082, 0.15, None),  # 5
        (202.12097, 8.2488, 1.43387),
        (-174.56398, 5.52252, None),
        (130.72546, 7.75647, 1.729157),
        (-277.21316, 0.15, None),
        (51.26048, 5.75366, 1.816),  # 10
        (103.50442, d11, None),
        (40.30167, 1.0, 1.882997),
        (14.3748, 6.64137, None),
        (-44.26823, 4.12247, 1.95906),
        (-17.34279, 0.75, 1.882997),  # 15
        (33.0775, 0.3, None),
        (23.07848, 5.06268, 1.613397),
        (-31.97426, 1.0, None),
        (-20.45576, 0.75, 1.743198),
        (-75.66571, d20, None),  # 20
        (-21.28881, 0.75, 1.754998),
        (30.1646, 3.20766, 1.84649),
        (962.85645, d23, None),
        (INF, 1.338, None),
        (-513.75388, 4.44, 1.670029),  # 25
        (-29.51785, 0.15, None),
        (42.71785, 3.88, 1.48749),
        (367.25885, 0.15, None),
        (76.36769, 5.32854, 1.50127),
        (-34.85882, 1.2, 1.882997),  # 30
        (-336.68517, 33.0, None),
        (79.35416, 6.19589, 1.48749),
        (-78.66323, 0.15, None),
        (-174.28704, 1.4, 1.834),
        (18.9704, 7.07764, 1.51633),  # 35
        (-84.05581, 0.86168, None),
        (38.64148, 7.67377, 1.517417),
        (-22.91864, 1.4, 1.882997),
        (-173.7396, 0.15, None),
        (119.16208, 6.64543, 1.517417),  # 40
        (-27.0574, 4.7, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),
        (INF, 9.58, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9678318B2/embodiment-6")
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
