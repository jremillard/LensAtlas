"""Zoom lens, 9 elements, 32.2 to 50.2 mm, f/4.8 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d18
    1: (304.096, 43.83, 38.204097),
    2: (333.282, 2.5, 50.347911),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (129.94, 5.1, 1.6968),  # 1
        (-389.343, 3.4, None),
        (420.356, 2.1, 1.8061),
        (65.941, 5.5, None),
        (171.109, 2.0, 1.8061),  # 5
        (32.566, 8.1, None),
        (38.216, 4.0, 1.80518),
        (72.563, d8, None),
        (22.55, 2.8, 1.8061),
        (103.797, 0.1, None),  # 10
        (16.987, 2.7, 1.72916),
        (38.277, 1.97, None),
        (255.112, 1.25, 1.80518),
        (13.169, 6.15, None),
        (-100.371, 2.8, 1.72916),  # 15
        (-41.793, 0.2, None),
        (256.437, 2.5, 1.734),
        (-81.925, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4474436A/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
