"""Camera lens, 8 elements, 51.61 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d16
    1: (INF, 4.0, 2.0, 2.0, 37.033132),
    2: (75.977381, 11.2, 24.0, 28.0, 38.131391),
}


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (65.2, 2.8, 1.7859),  # 1
        (-646.44, 0.15, None),
        (20.2, 2.97, 1.8061),
        (44.49, 0.7, None),
        (84.16, 2.07, 1.69895),  # 5
        (15.86, d6, None),
        (INF, 5.0, None),
        (-13.84, 1.97, 1.72825),
        (-40.0, 2.86, 1.7859),
        (-17.84, 0.15, None),  # 10
        (-117.46, 2.3, 1.7725),
        (-31.52, d12, None),
        (-75.6, 2.5, 1.48749),
        (-44.81, d14, None),
        (-64.38, 1.6, 1.53172),  # 15
        (-117.76, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4807983A/example-6")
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
print(json.dumps(out))
