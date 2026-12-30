"""Zoom lens, 12 elements, 76 to 146 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d13, d22
    1: (INF, 2.316, 21.452, 11.069, 51.26846),
    2: (3756.8, 5.929, 21.452, 11.069, 51.26844),
    3: (INF, 31.938, 0.63, 2.269, 51.30853),
    4: (7509.4, 33.718, 0.63, 2.269, 51.30851),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (103.8824, 6.5, 1.62041),  # 1
        (-106.7019, 2.5, 1.78472),
        (-602.4131, 0.2, None),
        (191.3289, 4.0, 1.58913),
        (INF, d5, None),  # 5
        (-111.4801, 4.0, 1.84666),
        (-43.1454, 1.7, 1.48749),
        (54.7964, 4.7, None),
        (-41.3299, 1.4, 1.54771),
        (141.4656, d10, None),  # 10
        (118.5101, 6.5, 1.48749),
        (-27.0792, 2.0, 1.74077),
        (-48.834, d13, None),
        (INF, 1.5, None),
        (23.5727, 6.7, 1.48749),  # 15
        (403.4998, 0.7, None),
        (911.4731, 2.1369, 1.834),
        (111.1759, 19.7725, None),
        (60.8755, 3.2, 1.6398),
        (-328.0102, 3.7, None),  # 20
        (-19.8174, 2.0, 1.83481),
        (-37.8971, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4582399A/embodiment-3")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
