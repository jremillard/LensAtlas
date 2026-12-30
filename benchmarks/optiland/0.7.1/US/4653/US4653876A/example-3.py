"""Macro lens, 7 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d13
    1: (INF, 2.5, 73.929295),
    2: (153.16608, 70.0, 73.928132),
}


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (61.196, 6.91, 1.8061),  # 1
        (-444.535, 7.32, None),
        (-47.433, 1.6, 1.6727),
        (89.032, 6.92, None),
        (-46.583, 2.0, 1.72151),  # 5
        (332.205, 7.52, 1.7725),
        (-40.24, 0.1, None),
        (364.823, 5.61, 1.7859),
        (-87.502, d9, None),
        (-96.89, 4.5, 1.783),  # 10
        (-57.492, 8.46, None),
        (-47.87, 3.0, 1.6393),
        (-157.202, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653876A/example-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
