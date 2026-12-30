"""Zoom lens, 12 elements, 72 to 145 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d13, d21
    1: (7.664, 34.522, 6.6, 80.29081),
    2: (25.864, 16.322, 24.8, 80.25658),
    3: (39.514, 2.672, 38.45, 80.255531),
}


def rows(d3, d8, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (148.243, 2.7, 1.7552),  # 1
        (63.55, 10.5, 1.66672),
        (-328.059, d3, None),
        (-116.516, 2.0, 1.60311),
        (88.058, 3.2, None),  # 5
        (-134.676, 2.0, 1.60311),
        (46.494, 4.0, 1.7552),
        (203.229, d8, None),
        (-586.221, 4.0, 1.60311),
        (-74.988, 0.15, None),  # 10
        (77.079, 5.0, 1.60311),
        (-57.304, 1.8, 1.7552),
        (-405.975, d13, None),
        (-61.151, 1.8, 1.53996),
        (349.769, 0.15, None),  # 15
        (49.582, 4.0, 1.66755),
        (-181.288, 9.98, None),
        (-71.788, 1.5, 1.6398),
        (39.074, 7.0, None),
        (114.002, 4.0, 1.6968),  # 20
        (-47.524, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4232942A/example-3")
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
