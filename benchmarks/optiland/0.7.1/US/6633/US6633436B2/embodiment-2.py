"""Zoom lens for a projector, 12 elements, 36.75 to 43.75 mm, f/2.3 to 2.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d14, d16, d21, d25
    1: (8.58, 12.92, 1.38, 9.4, 0.6, 0.887),
    2: (5.82, 13.68, 3.08, 8.47, 1.84, 0.8624),
    3: (3.41, 14.4, 4.9, 7.48, 2.69, 0.8548),
}


def rows(d6, d12, d14, d16, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (107.035, 2.7, 1.83876),  # 1
        (-1008.216, 0.15, None),
        (45.214, 1.5, 1.48898),
        (18.609, 7.56, None),
        (-39.519, 1.3, 1.66966),  # 5
        (155.163, d6, None),
        (-115.925, 1.81, 1.83876),
        (-56.016, 0.15, None),
        (40.127, 4.76, 1.81028),
        (-41.022, 0.2, None),  # 10
        (-38.226, 1.2, 1.85415),
        (-146.297, d12, None),
        (64.718, 3.14, 1.59119),
        (-44.978, d14, None),
        (-98.593, 0.85, 1.48898),  # 15
        (27.276, d16, None),
        (-16.187, 1.54, 1.73365),
        (61.13, 8.63, 1.48898),
        (-22.973, 0.15, None),
        (-117.987, 4.2, 1.6612),  # 20
        (-37.794, d21, None),
        (66.049, 6.55, 1.7235),
        (-83.79, 12.0, None),
        (INF, 35.0, 1.51805),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633436B2/embodiment-2")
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
