"""Zoom lens, 9 elements, 36 to 78.799 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (10.8394, 9.240276),
    2: (4.8954, 27.438775),
    3: (1.4954, 50.223858),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (28.736, 3.3, 1.77279),  # 1
        (54.611, 2.0, None),
        (-26.717, 4.0, 1.79631),
        (108.044, 8.0, 1.62374),
        (-111.993, 0.1, None),  # 5
        (36.746, 4.0, 1.66755),
        (-9.551, 2.0, 1.79504),
        (-24.926, 1.489, None),
        (-286.558, 1.2, 1.67003),
        (-46.478, d10, None),  # 10
        (-40.38, 3.0, 1.79504),
        (-15.986, 0.8, None),
        (-18.789, 1.2, 1.834),
        (-44.492, 3.5, None),
        (-12.981, 1.3, 1.834),  # 15
        (-51.24, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-7")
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
