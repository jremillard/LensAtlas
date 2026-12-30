"""Camera lens with a teleconverter that focuses, 93 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d19
    1: (INF, 2.0, 52.179),
    2: (987.1, 5.0, 49.179),
}


def rows(d11, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (38.6, 3.01, 1.781),  # 1
        (341.34, 0.12, None),
        (20.07, 3.45, 1.7495),
        (30.1, 1.39, None),
        (71.78, 1.21, 1.7006),  # 5
        (15.91, 9.42, None),
        (-13.38, 1.21, 1.6398),
        (-75.2, 3.98, 1.7545),
        (-18.2, 0.12, None),
        (639.96, 3.06, 1.6968),  # 10
        (-33.71, d11, None),
        (262.97, 1.1, 1.7425),
        (16.46, 8.0, 1.5927),
        (-25.7, 1.1, 1.7545),
        (71.0, 14.31, None),  # 15
        (-103.72, 1.5, 1.8052),
        (112.42, 0.53, None),
        (67.08, 8.0, 1.5111),
        (-31.44, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4837594A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
