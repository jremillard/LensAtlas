"""Zoom lens, 16 elements, 28.8 to 97 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d19, d24, d27
    1: (38.047, 3.276, 13.647, 0.831, 41.868946),
    2: (13.969, 12.623, 8.514, 5.963, 41.869813),
    3: (0.913, 27.011, 1.779, 12.699, 41.871555),
}


def rows(d7, d14, d19, d24, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (167.347, 4.5, 1.65844),  # 1
        (-519.92, 0.1, None),
        (131.827, 2.0, 1.713),
        (38.0, 7.33, None),
        (-153.44, 1.5, 1.755),  # 5
        (37.832, 3.9, 1.84666),
        (75.998, d7, None),
        (87.981, 4.88, 1.6968),
        (-34.19, 1.1, 1.84666),
        (-112.137, 0.1, None),  # 10
        (165.71, 3.04, 1.5168),
        (-67.114, 0.1, None),
        (27.957, 4.0, 1.5168),
        (76.952, d14, None),
        (67.435, 1.0, 1.5168),  # 15
        (36.999, 1.9, None),
        (-32.339, 1.0, 1.6968),
        (17.706, 2.2, 1.80518),
        (46.091, d19, None),
        (-639.11, 3.92, 1.744),  # 20
        (-28.382, 0.1, None),
        (68.486, 7.5, 1.58913),
        (-21.141, 1.1, 1.80518),
        (-5298.5, d24, None),
        (237.362, 1.2, 1.713),  # 25
        (54.862, 3.4, 1.68893),
        (-352.816, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4527867A/embodiment-4")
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
