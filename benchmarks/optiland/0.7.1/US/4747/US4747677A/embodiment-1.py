"""Camera lens, 7 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d8, d11, d13
    1: (INF, 0.2243, 0.0062, 0.441335),
    2: (20.837492, 0.2393, 0.0162, 0.48422),
    3: (10.752313, 0.2385, 0.0324, 0.530751),
    4: (5.686098, 0.2243, 0.0762, 0.625966),
}


def rows(d8, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (0.6477, 0.078, 1.617),  # 1
        (3.2938, 0.004, None),
        (0.4539, 0.0562, 1.497),
        (0.886, 0.0064, None),
        (0.3857, 0.1116, 1.6425),  # 5
        (0.4485, 0.0432, None),
        (0.7022, 0.0197, 1.7552),
        (0.2314, d8, None),
        (-0.3745, 0.0495, 1.5814),
        (0.6167, 0.0777, 1.744),  # 10
        (-0.5743, d11, None),
        (1.8142, 0.0417, 1.697),
        (-1.1928, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4747677A/embodiment-1")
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
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = abs(magnification(lens))
print(json.dumps(out))
