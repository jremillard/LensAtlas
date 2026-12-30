"""Camera lens, 9 elements, 100 mm, f/2.83. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d12, d18
    1: (INF, 5.5, 24.0, 49.798541),
    2: (266.6, 18.54, 16.55, 81.398998),
    3: (167.4, 27.94, 1.56, 119.665874),
}


def rows(d8, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (1678.865, 3.5, 1.618),  # 1
        (-133.505, 0.15, None),
        (41.012, 3.6, 1.7725),
        (88.521, 0.15, None),
        (29.608, 5.2, 1.7725),  # 5
        (125.483, 0.11, None),
        (140.816, 2.5, 1.74),
        (21.666, d8, None),
        (7721.406, 1.8, 1.6968),
        (67.239, 7.8, None),  # 10
        (-27.191, 3.5, 1.834),
        (-27.737, d12, None),
        (-26.855, 2.5, 1.80741),
        (-35.426, 0.15, None),
        (-54.306, 3.2, 1.618),  # 15
        (-36.698, 0.15, None),
        (115.51, 3.6, 1.618),
        (-266.613, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4764000A/embodiment-6")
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
