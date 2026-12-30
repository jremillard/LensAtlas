"""Telephoto lens, 9 elements, 100 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d11, d14, d16
    1: (INF, 1.38, 13.79, 20.759582),
    2: (624.419688, 5.37, 13.79, 16.738528),
    3: (620.332986, 4.89, 10.28, 20.744542),
}


def rows(d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (19.701, 4.11, 1.497),  # 1
        (138.854, 0.39, None),
        (23.813, 2.63, 1.497),
        (51.454, 8.06, None),
        (-77.251, 1.09, 1.834),  # 5
        (12.833, 0.18, None),
        (11.341, 3.62, 1.497),
        (-82.282, 4.46, None),
        (14.271, 3.17, 1.62004),
        (-10.191, 0.86, 1.7859),  # 10
        (35.286, d11, None),
        (-236.315, 1.55, 1.834),
        (-10.636, 0.69, 1.7725),
        (13.382, d14, None),
        (21.701, 1.55, 1.56444),  # 15
        (58.77, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812026A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
