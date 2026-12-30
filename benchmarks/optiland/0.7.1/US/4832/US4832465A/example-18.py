"""Zoom copying lens, 189 mm F/6.7, magnification 0.64 to 1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (6.11, 410.278),
    2: (3.0, 349.883),
    3: (8.06, 258.595),
}


def rows(d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (36.092, 6.44, 1.72916),  # 1
        (120.718, 2.48, None),
        (-738.498, 1.8, 1.58144),
        (31.8, 17.79, None),
        (81.786, 4.61, 1.6395),  # 5
        (-117.211, d6, None),
        (197.585, 2.11, 1.53172),
        (64.447, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4832465A/example-18")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_first"] = focal_length(build(table[0:6]))
out["f_second"] = focal_length(build(table[6:8]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
